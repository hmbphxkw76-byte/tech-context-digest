"""证据强度审计（对抗审查的机械前置）。

目的：在人工/子代理对抗之前，先用可复算的规则把 42 个 run 的薄弱证据条目清出来。
规则只做「可被运行证明」的检查，不做文风判断：
  W1 数字越界：声明句中的数值在 anchor 文本里找不到（含全角数字、去逗号归一）
  W2 锚点过短：anchor 长度 < 24 字符，难以支撑长句断言
  W3 单源官方：self_level=official_verified 且 source_count<=1 且 independent_count==0
  W4 非官方类型：来源域在主题白名单中 type 非 official（organization/platform/industry/paper）
  W5 日期越界：声明句中的和历/年月日 token 未出现在 anchor
输出：按 run 汇总的 TSV 与逐条问题清单；退出码 0（只报告，不阻断）。
用法：python -m engine.tools.evidence_audit [--runs 'jp-*'] [--tsv out.tsv]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from engine.tools import policy as P  # noqa: E402
from engine.tools import snapshots as S  # noqa: E402

RUNS_DIR = ROOT / "runtime" / "agent"
# 审计输入留档：runtime 不入库且会被清理，历史 run 的 C0/C4 消失后本模块的
# W1–W8 判据便无法复核。每次审计同步落一份只读副本，作为「可复算」的持久依据。
ARCHIVE_DIR = ROOT / "data" / "processed" / "evidence_audit_inputs"
THEME = "japan"  # 默认/回退主题；各 run 按自身 C0.theme 取白名单（见 _run_theme）

_ZEN = str.maketrans("０１２３４５６７８９．，", "0123456789.,")
_NUM = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
_DATE = re.compile(r"(?:令和\s*\d+\s*年(?:\s*\d+\s*月(?:\s*\d+\s*日)?)?|\d{4}\s*年\s*\d+\s*月\s*\d+\s*日|\d+\s*月\s*\d+\s*日)")


def _nums(text: str) -> set[float]:
    out = set()
    for m in _NUM.finditer(text.translate(_ZEN)):
        raw = m.group(0).replace(",", "")
        try:
            out.add(float(raw))
        except ValueError:
            continue
    return out


def _dates(text: str) -> set[str]:
    norm = lambda t: re.sub(r"\s+", "", t.translate(_ZEN))  # noqa: E731
    return {norm(m.group(0)) for m in _DATE.finditer(text.translate(_ZEN))}


ANN = re.compile(r"[（(〈《]\s*\d{4}\s*[-.]\s*\d{1,2}[^）)〉》]*[）)〉》]")


def _strip_annot(text: str) -> str:
    """把「令和 9 年 4 月 1 日（2027-04-01）」这类括注换算从待检文本中剔除，避免把显式标注误判为无据。"""
    return ANN.sub("", text)


def _notation_class(value: float, body: str) -> str:
    """数值相对快照的记数法关系：anchor 命中 / 换算可得(W6) / 无据(W7)。"""
    digits = str(int(value)) if float(value).is_integer() else str(value)
    cands = {digits, digits.replace(".", "")}
    cands.add(f"{int(value):,}" if float(value).is_integer() else f"{value:,}")
    if float(value).is_integer():
        n = int(value)
        cands |= {f"{n // 10000}万{n % 10000:,}", f"{n / 10000:.1f}万", f"{n / 10000:.2f}万"}
        cands |= {f"{n // 100000000}億{n % 100000000:,}"}
    flat = re.sub(r"[\s,]", "", body.translate(_ZEN))
    return "W6换算" if any(c and re.sub(r"[\s,]", "", c) in flat for c in cands) else "W7无据"


def _date_class(date_token: str, body: str) -> str:
    norm = lambda t: re.sub(r"\s+", "", t.translate(_ZEN))  # noqa: E731
    flat = norm(body)
    if norm(date_token) in flat:
        return "OK"
    m = re.search(r"(?:令和\s*(\d+)|(\d{4}))\s*年", date_token)
    if not m:
        return "W7无据"
    if m.group(1):
        era = int(m.group(1))
        return "W6换算" if ("令和" in body and str(era) in body) else "W7无据"
    year = int(m.group(2))
    era = year - 2018
    return "W6换算" if (f"令和{era}" in body or f"令和{era}" in body.translate(_ZEN)) else "W7无据"


def archive_run_inputs(run_id: str) -> dict | None:
    """把审计输入（C0/C4 原文）留档；runtime 缺失返回 None（无处可复制）。

    合成夹具 run（drive_e2e 的 verify-*）不留档：其契约是构造样本，
    混入 data/processed 会污染可复算证据层。
    """
    from engine.tools.retrieval import is_synthetic_run
    if is_synthetic_run(run_id):
        return None
    base = RUNS_DIR / run_id / "1"
    if not (base / "C4.json").exists():
        return None
    payload: dict = {"run_id": run_id}
    for key, name in (("c0", "C0.json"), ("c4", "C4.json")):
        path = base / name
        try:
            payload[key] = json.loads(path.read_text(encoding="utf-8")) \
                if path.exists() else None
        except (OSError, ValueError):
            payload[key] = None
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    (ARCHIVE_DIR / f"{run_id}.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload


def load_run_inputs(run_id: str) -> tuple[dict | None, dict | None]:
    """读取 (C0, C4)：优先 runtime 原文，缺失时回读留档（历史 run 的唯一来源）。"""
    payload: dict | None = None
    base = RUNS_DIR / run_id / "1"
    if (base / "C4.json").exists():
        try:
            payload = {
                "c0": json.loads((base / "C0.json").read_text(encoding="utf-8"))
                        if (base / "C0.json").exists() else None,
                "c4": json.loads((base / "C4.json").read_text(encoding="utf-8")),
            }
        except (OSError, ValueError):
            payload = None
    if payload is None:
        archived = ARCHIVE_DIR / f"{run_id}.json"
        if archived.exists():
            try:
                doc = json.loads(archived.read_text(encoding="utf-8"))
                payload = {"c0": doc.get("c0"), "c4": doc.get("c4")}
            except (OSError, ValueError):
                payload = None
    if not payload or payload.get("c4") is None:
        return None, None
    return payload.get("c0"), payload["c4"]


def _run_theme(run_id: str) -> str:
    """取该 run 的 C0.theme；缺失或损坏时回退默认主题，避免误报。"""
    c0, _ = load_run_inputs(run_id)
    return str((c0 or {}).get("theme") or THEME)


def _domain_types(theme: str = THEME) -> dict[str, dict]:
    types: dict[str, dict] = {}
    for entry in P.theme_whitelist(theme):
        types[entry["domain"]] = entry
    return types


def audit_run(run_id: str) -> dict | None:
    """审计单个 run；runtime 与留档均无 C4 时返回 None（跳过，不伪造结论）。"""
    c0, c4 = load_run_inputs(run_id)
    if c4 is None:
        return None
    archive_run_inputs(run_id)  # runtime 尚在则同步留档，供日后清理仍可复算
    types = _domain_types(str((c0 or {}).get("theme") or THEME))
    findings: list[dict] = []
    for claim in c4.get("claims", []):
        cid = claim.get("claim_id", "?")
        stmt = str(claim.get("statement", ""))
        basis = claim.get("level_basis", {}) or {}
        anchor = str(basis.get("anchor", ""))
        why: list[str] = []
        stmt_chk = _strip_annot(stmt)

        body_txt = ""
        ok_body, body_path = S.resolve_archive(basis.get("archive_hash", ""))
        if ok_body:
            body_txt = Path(body_path).read_text(encoding="utf-8")
        missing_nums = sorted(_nums(stmt_chk) - _nums(anchor))
        w6 = [n for n in missing_nums if _notation_class(n, body_txt) == "W6换算"]
        w7 = [n for n in missing_nums if _notation_class(n, body_txt) == "W7无据"]
        if w6:
            why.append("W6换算未标注:" + ",".join(str(int(n)) if float(n).is_integer() else str(n)
                                                for n in w6[:3]))
        if w7:
            why.append("W7数字无据:" + ",".join(str(int(n)) if float(n).is_integer() else str(n)
                                             for n in w7[:3]))
        if len(re.sub(r"\s+", "", anchor)) < 24:
            why.append(f"W2锚点过短({len(re.sub(r' ', '', anchor))}字)")
        if (str(claim.get("self_level", "")) == "official_verified"
                and int(basis.get("source_count", 0) or 0) <= 1
                and int(basis.get("independent_count", 0) or 0) == 0):
            why.append("W3单源官方")
        dom = str(basis.get("domain", ""))
        meta = types.get(dom)
        if meta and meta.get("type") != "official":
            why.append(f"W4非官方类型({meta.get('type')})")
        if int(basis.get("source_count", 0) or 0) >= 2 \
                and not str(claim.get("caliber_key", "")).strip():
            why.append("W8多源缺口径")
        missing_dates = _dates(stmt) - _dates(anchor)
        if missing_dates:
            d6 = [d for d in missing_dates if _date_class(d, body_txt) == "W6换算"]
            d7 = [d for d in missing_dates if _date_class(d, body_txt) == "W7无据"]
            missing_dates = d6 + d7
            if d6:
                why.append("W6纪年换算:" + "/".join(sorted(d6)[:2]))
            if d7:
                why.append("W5日期无据:" + "/".join(sorted(d7)[:2]))
        if why:
            findings.append({"claim_id": cid, "why": why, "domain": dom,
                             "self_level": claim.get("self_level", ""),
                             "stmt": stmt[:90]})
    return {"run_id": run_id, "claims": len(c4.get("claims", [])),
            "findings": findings}


def main() -> int:
    ap = argparse.ArgumentParser(prog="evidence_audit")
    ap.add_argument("--runs", default="*",
                    help="run 目录 glob（默认 *，与 verify 的汇总口径一致）")
    ap.add_argument("--tsv", default=None)
    args = ap.parse_args()

    rows: list[tuple[int, str, str]] = []
    details: list[dict] = []
    for base in sorted(RUNS_DIR.glob(args.runs)):
        if base.name.startswith("verify-"):
            continue
        if not (base / "1" / "C4.json").exists():
            continue
        rep = audit_run(base.name)
        if rep is None:
            continue
        details.append(rep)
        rows.append((len(rep["findings"]), rep["run_id"],
                     "; ".join(f"{f['claim_id']}:{'+'.join(f['why'])}"
                               for f in rep["findings"])[:160]))
    rows.sort(reverse=True)
    lines = ["weak\trun\titems"]
    lines += [f"{n}\t{rid}\t{txt}" for n, rid, txt in rows if n]
    text = "\n".join(lines) + "\n"
    if args.tsv:
        Path(args.tsv).write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"# 合计 {sum(n for n, _, _ in rows)} 条薄弱项，覆盖 "
          f"{sum(1 for n, _, _ in rows if n)}/{len(rows)} 个 run", file=sys.stderr)
    (ROOT / "data" / "processed").mkdir(parents=True, exist_ok=True)
    (ROOT / "data" / "processed" / "evidence_audit.json").write_text(
        json.dumps(details, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
