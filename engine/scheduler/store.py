"""契约产物落盘：写入新版前归档旧版，兑现「通过后版本化不可变」。

依据 engine/docs/rebuild-blueprint.md §6 不变量与 §14 存储布局。
内容生产者（IDE 模型 / CrewAI 单元）一律经 ``save_contract`` 写契约：
已存在且内容不同时，旧版另存为 ``<run>/<attempt>/CN.vK.json``（K 递增）。
归档只读不改，主契约路径 ``CN.json`` 始终指向最新版。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from engine.tools import contracts as C

ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / "runtime" / "agent"
ARCHIVE_RE = re.compile(r"^(?P<code>C\d+)\.v(?P<k>\d+)\.json$")


class ContractInvalid(RuntimeError):
    """契约未通过自身 validate()——禁止经唯一入口落盘。"""


def next_attempt(run_id: str) -> int:
    """该 run 的下一个 attempt 号（已有最大 attempt + 1；无则 1）。"""
    base = RUNS_ROOT / run_id
    if not base.is_dir():
        return 1
    nums = [int(p.name) for p in base.iterdir() if p.is_dir() and p.name.isdigit()]
    return max(nums) + 1 if nums else 1


def versions(run: Path, code: str) -> list[int]:
    """已有的归档版本号（升序）。"""
    out = []
    for path in run.glob("*.json"):
        match = ARCHIVE_RE.match(path.name)
        if match and match.group("code") == code:
            out.append(int(match.group("k")))
    return sorted(out)


def _dump(data: dict) -> str:
    # 尾部换行与仓库契约文件既有字节一致，避免指纹因排版差异漂移
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def _same_content(target: Path, data: dict) -> bool:
    """语义等价即视为未变：仅格式差异不触发归档，避免为排版噪音留历史。"""
    try:
        return json.loads(target.read_text(encoding="utf-8")) == data
    except (OSError, ValueError):
        return False


def save_contract(run: Path, code: str, data: dict) -> Path:
    """唯一验收入口（蓝图 §13.6）：写入前跑契约自身 validate()，不合格即拒。

    写入 ``CN.json``；若磁盘上的旧版内容不同，先归档为 ``CN.vK.json``。
    内容相同（含仅格式差异）则不产生新归档（幂等重写不制造噪音）。
    """
    problems = C.contract_problems(code, data)
    if problems:
        raise ContractInvalid(f"{code} 未通过校验，拒绝写入：{'；'.join(problems)}")
    run.mkdir(parents=True, exist_ok=True)
    target = run / f"{code}.json"
    payload = _dump(data)
    if target.exists() and not _same_content(target, data):
        nxt = (versions(run, code) or [0])[-1] + 1
        (run / f"{code}.v{nxt}.json").write_text(
            target.read_text(encoding="utf-8"), encoding="utf-8")
    target.write_text(payload, encoding="utf-8")
    return target


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp)
        def item(i: int) -> dict:
            return {"item_id": f"i-{i}", "url": f"https://example.org/{i}",
                    "domain": "example.org", "tier": "media", "lang": "en",
                    "snapshot_ref": f"sha256:{i}",
                    "fetched_at": "2026-12-31T00:00:00Z"}

        first, second = item(1), item(2)
        save_contract(run, "C1", first)
        assert (run / "C1.json").read_text(encoding="utf-8") == _dump(first)
        assert versions(run, "C1") == [], "首次写入不应产生归档"

        save_contract(run, "C1", first)
        assert versions(run, "C1") == [], "内容相同的重写不应产生归档"

        save_contract(run, "C1", second)
        assert versions(run, "C1") == [1], versions(run, "C1")
        archived = run / "C1.v1.json"
        assert archived.read_text(encoding="utf-8") == _dump(first), "旧版未原样归档"
        assert json.loads((run / "C1.json").read_text(encoding="utf-8")) == second

        save_contract(run, "C1", first)
        assert versions(run, "C1") == [1, 2], versions(run, "C1")

        # 反例：不合格契约必须被唯一入口拒绝（不得落盘）
        try:
            save_contract(run, "C1", {"item_id": "i-3"})
        except ContractInvalid:
            pass
        else:
            raise AssertionError("不合规 C1 竟被写入")
        assert json.loads((run / "C1.json").read_text(encoding="utf-8"))["item_id"] == "i-1"
    print("[OK] 契约归档自检通过（版本化 + 校验拒写反例）")
    return 0


CONTRACT_CODES = ("C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7")


def import_handwritten(run: Path, codes: tuple[str, ...] = CONTRACT_CODES) -> list[Path]:
    """把已存在于盘面的手写契约经唯一入口重新落盘（幂等）。

    用途：生成器直写的 run 与 CrewAI 工具链共用同一入口后补登记，
    使「契约经入口写入」在生产路径上成立；内容语义未变时不产生归档。
    """
    written: list[Path] = []
    for code in codes:
        source = run / f"{code}.json"
        if not source.exists():
            continue
        data = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError(f"{source} 不是对象契约")
        written.append(save_contract(run, code, data))
    return written


def main(argv: list[str]) -> int:
    import argparse
    parser = argparse.ArgumentParser(prog="store")
    sub = parser.add_subparsers(dest="cmd", required=True)
    imp = sub.add_parser("import-handwritten", help="把手写契约经唯一入口重新落盘")
    imp.add_argument("run_id")
    imp.add_argument("--attempt", default="1")
    imp.add_argument("--all", action="store_true", help="扫描 runtime/agent 下全部 run")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    runs_dir = root / "runtime" / "agent"
    def _attempt_dirs(base: Path) -> list[Path]:
        """run 目录下含契约的 attempt 子目录；契约直接落在根目录时返回自身。"""
        direct = base if (base / "C0.json").exists() else None
        subs = [p for p in sorted(base.iterdir())
                if p.is_dir() and (p / "C0.json").exists()]
        return [direct] if direct else subs

    bases = ([p for p in sorted(runs_dir.iterdir())
              if p.is_dir() and not p.name.startswith("verify-")]
             if args.all else [runs_dir / args.run_id / args.attempt])
    total = 0
    for base in bases:
        if not base.is_dir():
            print(f"跳过（不存在）：{base}")
            continue
        for run in _attempt_dirs(base):
            paths = import_handwritten(run)
            total += len(paths)
            print(f"[OK] {base.name}/{run.name}: 经入口写入 {len(paths)} 份契约")
    print(f"合计 {total} 份")
    return 0


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        raise SystemExit(main(sys.argv[1:]))
    raise SystemExit(self_test())
