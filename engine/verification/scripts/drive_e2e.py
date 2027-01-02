"""tech-context-digest 端到端验证驱动（合成样本，不冒充真实统计）。

用法：
  python drive_e2e.py doctor      # 前置检查：门禁＋工作区状态
  python drive_e2e.py happy       # 造 C0-C7 合成 run，首轮 orchestrate
  python drive_e2e.py resume      # 再跑一轮，期望全 skipped
  python drive_e2e.py tamper      # 改 C4 后再跑，期望仅 verify 重跑
  python drive_e2e.py lineage     # 改 C2 后血缘下游重跑，回执指纹刷新
  python drive_e2e.py crash       # C4 损坏应停在 verify、state=failed 且不崩溃
  python drive_e2e.py theme <theme> [scope]   # 任选主题造 run，验证零代码接入
  python drive_e2e.py block       # 禁用域／伪造哈希／平级冲突应停在 verify 且 state=failed
  python drive_e2e.py gap         # 缺口补证闭环：签发/获批放行/未批拦截/越域拦截
  python drive_e2e.py cleanup     # 删除演示 run 产物（只删 runtime/agent/verify-*/）

判据（脚本以退出码表达）：
  happy   八阶段全 accepted，publish.synthesized=true，state=accepted
  resume  八阶段全 skipped，stopped_at=None
  tamper  verify=accepted，其余 skipped
  lineage screen/organize 重跑，C8 回执指纹刷新
  crash   停在 verify、state=failed、判定证据齐全
  block   stopped_at=verify，state=failed，failures.jsonl 存在（含未解决跨来源冲突）
  gap     阻断时签发 planned 工单；approved+同域放行；planned/越域均停在 verify

注意：happy/block 会向 engine/run_log/ledger.jsonl 追加审计事件（append-only，设计行为）。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from engine.scheduler import runner            # noqa: E402
from engine.scheduler import state as S        # noqa: E402
from engine.tools import contracts as C        # noqa: E402
from engine.tools.fingerprint import fingerprint_file  # noqa: E402

RUN_ID = "verify-e2e"
ATTEMPT = 1
SNAP_REL = "data/raw/economy/global/macro-outlook/imf-weo-2026-04.md"
ANCHOR = "World Economic Outlook, April 2026: Global Economy in the Shadow of War"
SENTENCE = "IMF 4 月 WEO 将全球增长置于战争阴影之下。"

# 骨架门禁 G4 要求 C6.sections 与 themes/<theme>/report_structures.yaml 逐字一致，
# 合成夹具必须从同一注册表取标题——不得硬编码某一主题的骨架
# （反例见 engine/docs/governance-review-2027-01-01-bi-zhi-3.md §四 G1）。

def structure_titles(theme: str, scope: str) -> tuple[list[str], str]:
    """从主题注册表解析合规骨架标题与其变体用途（注册表为唯一声明）。"""
    from engine.tools import skeleton as SK

    structure = SK.load_structure(theme)
    candidates, unique = SK.resolve_variants(structure, scope or "")
    if not candidates:
        raise SystemExit(f"主题 {theme} 未解析出任何骨架变体（scope={scope!r}）")
    if not unique:
        print(f"[fixture] 提示：hint={scope or '(空)'!r} 未唯一命中，"
              f"按首个候选变体构造（共 {len(candidates)} 个候选）")
    variant = candidates[0]
    return list(variant["skeleton"]), str(variant["usage"])


def c6_sections(text: str, titles: list[str], ref: str) -> list[dict]:
    return [{"title": t, "sentences": [{"text": text, "refs": [ref]}]}
            for t in titles]


def run_dir() -> Path:
    return S.run_dir(RUN_ID, ATTEMPT)


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _pick_sentence(body: str) -> str:
    """从快照正文取首个非标题、非元信息行作为可引用的句子。"""
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "-", "|", "*", ">", "_")):
            continue
        return stripped
    raise ValueError("快照正文为空，无法取句")


def theme_payloads(theme: str, scope: str, run_id: str) -> tuple[dict[str, dict], Path]:
    """按主题 profile 与已落盘快照构造一套 C0–C7：任意主题零代码可跑。"""
    from engine.tools import policy

    entries = policy.theme_whitelist(theme)
    if not entries:
        raise SystemExit(f"主题 {theme} 白名单为空，请先配置 themes/{theme}/profile.json")
    domain = str(entries[0]["domain"])
    snaps = sorted((ROOT / "data" / "raw" / theme).rglob("*.md"))
    if not snaps:
        raise SystemExit(f"{theme} 下无快照，请先采集并保存到 data/raw/{theme}/")
    snap = snaps[0]
    sentence = _pick_sentence(snap.read_text(encoding="utf-8"))
    digest = fingerprint_file(snap)
    rel = snap.relative_to(ROOT).as_posix()
    titles, usage = structure_titles(theme, scope)
    print(f"[fixture] 主题 {theme} 骨架变体：{usage}")
    return {
        "C0": {"scope": scope, "period": "2026-12", "cycle": "baseline",
               "theme": theme, "run_id": run_id,
               "allowed_domains": [str(e["domain"]) for e in entries],
               "metric_ids": []},
        "C1": {"items": [{"item_id": "i-1", "url": f"https://{domain}/",
                          "domain": domain, "tier": "official", "lang": "en",
                          "snapshot_ref": rel,
                          "fetched_at": "2026-12-29T00:00:00+08:00"}]},
        "C2": {"items": [{"item_id": "i-1", "dedup_key": domain,
                          "relevance_score": 0.9, "info_gain": 0.6,
                          "filter_reason": ""}]},
        "C3": {"items": [{"item_id": "i-1"}], "caliber_map": {}, "timeline": []},
        "C4": {"claims": [{
            "claim_id": "clm-theme-1", "statement": sentence, "locator": "#top",
            "level_basis": {"tier": "official", "domain": domain,
                            "source_count": 1, "independent_count": 0,
                            "archive_hash": digest, "locator": "p.1#para-1",
                            "anchor": sentence},
            "self_level": "official_verified",
            "valid_from": "2026-12-01", "valid_to": "2027-12-01"}]},
        "C5": {"units": [{"unit_id": "u-1", "statement": sentence,
                          "confidence": "medium",
                          "counterevidence": ["仅一家官方来源，未获第二家独立佐证"],
                          "third_party_response": "其他官方机构尚未发布同口径文件",
                          "evidence_ids": ["clm-theme-1"]}]},
        "C6": {"period": "2026-12", "declared_level": "single_source",
               "sections": c6_sections(sentence, titles, "clm-theme-1"),
               "decisions": [{"decision_id": "d-1", "statement": sentence,
                              "evidence_level": "single_source",
                              "confidence": "low",
                              "counterevidence": ["单一来源封顶"],
                              "triggers": ["出现第二家独立官方来源"],
                              "vetoes": ["仅有二手转述"],
                              "uncertainty": ["单一来源，代表性有限"]}],
               "pending": []},
        "C7": {"period": "2026-12", "declared_level": "single_source",
               "source_draft": "C6.json",
               "slides": [{"slide_id": "s-1", "kind": "content", "title": "读数",
                           "sentences": [{"text": sentence,
                                        "refs": ["clm-theme-1"]}],
                           "decision_refs": ["d-1"],
                           "speaker_notes": "朗读原文",
                           "visual": {"palette": "dark"}}],
               "style": {"palette": "dark"}, "pending": []},
    }, S.run_dir(run_id, ATTEMPT)


def payloads() -> dict[str, dict]:
    digest = fingerprint_file(ROOT / SNAP_REL)
    titles, usage = structure_titles("economy", "global/macro-outlook")
    assert titles == ["核心判断", "一、增长前景", "二、通胀与能源",
                      "三、风险与政策含义", "决策件",
                      "置信度标注", "信息差与未核验清单", "自动验证结果"], \
        f"economy 夹具漂移：{titles}"
    print(f"[fixture] 主题 economy 骨架变体：{usage}")
    return {
        "C0": {"scope": "global/macro-outlook", "period": "2026-12", "cycle": "monthly",
               "theme": "economy",
               "allowed_domains": ["imf.org", "worldbank.org", "bis.org", "reuters.com"],
               "metric_ids": ["weo_gdp_growth"]},
        "C1": {"items": [{"item_id": "i-1",
                          "url": "https://www.imf.org/en/publications/weo/issues/2026/04/14/world-economic-outlook-april-2026",
                          "domain": "imf.org", "tier": "official", "lang": "en",
                          "snapshot_ref": SNAP_REL,
                          "fetched_at": "2026-12-20T00:00:00+08:00"}]},
        "C2": {"items": [{"item_id": "i-1", "dedup_key": "imf-weo-2026-04",
                          "relevance_score": 0.9, "info_gain": 0.6, "filter_reason": ""}]},
        "C3": {"items": [{"item_id": "i-1", "metric_id": "weo_gdp_growth"}],
               "caliber_map": {"weo_gdp_growth": "IMF WEO 实际 GDP 增速（同比）"},
               "timeline": ["2026-04"]},
        "C4": {"claims": [{
            "claim_id": "clm-imf-1",
            "statement": "IMF 2026 年 4 月 WEO：全球经济在战争阴影下增长。",
            "locator": "#world-economic-outlook-april-2026-global-economy-in-the-shadow-of-war",
            "level_basis": {"tier": "official", "domain": "imf.org", "source_count": 1,
                            "independent_count": 0, "archive_hash": digest,
                            "locator": "p.1#para-1", "anchor": ANCHOR},
            "self_level": "official_verified",
            "valid_from": "2026-04-14", "valid_to": "2027-04-14"}]},
        "C5": {"units": [{"unit_id": "u-1", "statement": "全球增长读数偏弱但未见衰退。",
                          "confidence": "medium",
                          "counterevidence": ["地缘冲突升级可能进一步压制需求"],
                          "third_party_response": "主要央行维持紧缩倾向",
                          "evidence_ids": ["clm-imf-1"]}]},
        "C6": {"period": "2026-12", "declared_level": "single_source",
               "sections": c6_sections(SENTENCE, titles, "clm-imf-1"),
               "decisions": [{"decision_id": "d-1", "statement": SENTENCE,
                              "evidence_level": "single_source", "confidence": "low",
                              "counterevidence": ["单月样本，季节调整口径待核"],
                              "triggers": ["连续两期环比低于 -1%"],
                              "vetoes": ["数据修订未闭环"],
                              "uncertainty": ["样本期为单月"]}],
               "pending": []},
        "C7": {"period": "2026-12", "declared_level": "single_source",
               "source_draft": "C6.json",
               "slides": [{"slide_id": "s-1", "kind": "content", "title": "读数",
                           "sentences": [{"text": SENTENCE, "refs": ["clm-imf-1"]}],
                           "decision_refs": ["d-1"], "speaker_notes": "朗读原文",
                           "visual": {"palette": "dark"}}],
               "style": {"palette": "dark"}, "pending": []},
    }


def seed() -> None:
    """写入 C0-C7；已存在的产物先逐文件清除，避免残留状态混入。"""
    target = run_dir()
    if target.exists():
        for item in sorted(target.iterdir()):
            if item.is_file():
                item.unlink()
    target.mkdir(parents=True, exist_ok=True)
    for name, data in payloads().items():
        write_json(target / f"{name}.json", data)
    print(f"[seed] {target} 已写入 C0–C7（合成样本）")


def report(label: str) -> tuple[dict, object]:
    result = runner.orchestrate(RUN_ID, ATTEMPT)
    print(f"=== {label} ===")
    for item in result["phases"]:
        extra = " ".join(item.get("problems", []))
        print(f"  {item['phase']:<9} {item['status']:<9} {extra}")
    st = S.load_state(RUN_ID, ATTEMPT)
    print(f"  stopped_at={result['stopped_at']} state={st.status if st else '?'}")
    return result, st


def verdict(ok: bool, message: str) -> int:
    print(("PASS  " if ok else "FAIL  ") + message)
    return 0 if ok else 1


def mode_happy() -> int:
    seed()
    result, st = report("happy：首轮应全 accepted")
    ok = (result["stopped_at"] is None and st is not None and st.status == "accepted"
          and all(p["status"] == "accepted" for p in result["phases"])
          and next(p for p in result["phases"] if p["phase"] == "publish")["synthesized"])
    return verdict(ok, "八阶段 accepted 且 publish 由调度器合成 C8")


def mode_resume() -> int:
    if not (run_dir() / "C1.json").exists():
        return verdict(False, "尚未 seed，请先跑 happy")
    before = S.load_state(RUN_ID, ATTEMPT)
    before_hashes = list(before.history) if before else []
    result, after = report("resume：应全 skipped")
    after_hashes = list(after.history) if after else []
    ok = (result["stopped_at"] is None
          and all(p["status"] == "skipped" for p in result["phases"])
          and before_hashes == after_hashes)
    return verdict(ok, "八阶段全部复用验收、无重跑且验收哈希未变")


def mode_tamper() -> int:
    if not (run_dir() / "C4.json").exists():
        return verdict(False, "尚未 seed，请先跑 happy")
    path = run_dir() / "C4.json"
    c4 = read_json(path)
    c4["claims"][0]["level_basis"] = {"tier": "media", "domain": "reuters.com",
                                      "source_count": 1, "independent_count": 0}
    c4["claims"][0]["self_level"] = "single_source"
    write_json(path, c4)
    result, _ = report("tamper：改 C4 后 verify 与其直接下游 analyze 应重跑")
    status = {p["phase"]: p["status"] for p in result["phases"]}
    ok = (status["verify"] == "accepted" and status["analyze"] == "accepted"
          and status["publish"] == "accepted"
          and result["stopped_at"] is None
          and all(v == "skipped" for k, v in status.items()
                  if k not in ("verify", "analyze", "publish")))
    return verdict(ok, "verify 与直接下游重跑、回执刷新，其余阶段复用验收")


def mode_block() -> int:
    seed()
    path = run_dir() / "C4.json"
    c4 = read_json(path)
    original_digest = c4["claims"][0]["level_basis"]["archive_hash"]
    basis = c4["claims"][0]["level_basis"]
    basis["domain"] = "random-blog.example"
    basis["archive_hash"] = "deadbeef"
    c4["claims"][0]["self_level"] = "single_source"
    c4["claims"][0]["metric_id"] = "weo_gdp_growth"
    c4["claims"][0]["caliber_key"] = "yoy"
    # 同指标、同口径、同秩同级平级相反陈述：G2 必须按未解决冲突拦下。
    c4["claims"].append({
        "claim_id": "clm-imf-conflict", "statement": "IMF 认为全球增长仍然稳健。",
        "locator": ANCHOR,
        "level_basis": {"tier": "official", "domain": "imf.org",
                        "source_count": 1, "independent_count": 0,
                        "archive_hash": original_digest, "locator": "p.1#para-1",
                        "anchor": ANCHOR},
        "self_level": "single_source",
        "metric_id": "weo_gdp_growth", "caliber_key": "yoy",
        "valid_from": "2026-04-14", "valid_to": "2027-04-14"})
    # 正确持久化：声明必须与唯一函数实算一致；篡改声明应被校验拦下。
    parsed = [C.claim_from_dict(d) for d in c4["claims"]]
    declared = C.resolve_conflicts(parsed, str(c4.get("period", "")))
    assert not C.conflict_declaration_problems(parsed, declared), "一致声明被误报"
    tampered = [dict(r, winner_claim_id="clm-imf-1") for r in declared if r["unresolved"]]
    assert C.conflict_declaration_problems(parsed, tampered), "篡改声明未被拦下"
    c4["conflicts"] = declared
    write_json(path, c4)
    result, st = report("block：坏证据应停在 verify")
    ok = (result["stopped_at"] == "verify" and st is not None and st.status == "failed"
          and (run_dir() / "failures.jsonl").exists())
    if ok:
        print("NOTE  此时 `python -m engine verify` 会因 run_products 复验到该失败 run 而报 FAIL，")
        print("      这正是复验在起作用；执行 cleanup 后恢复全绿。")
    return verdict(ok, "未过 G2 不得进入分析，终态 failed 且留痕")


def mode_lineage() -> int:
    """改上游 C2：血缘下游应重跑，回执指纹应同步刷新。"""
    if not (run_dir() / "C2.json").exists():
        return verdict(False, "尚未 seed，请先跑 happy")
    path = run_dir() / "C2.json"
    data = read_json(path)
    data["items"][0]["dedup_key"] = "imf-weo-2026-04-revised"
    write_json(path, data)
    result, st = report("lineage：改 C2 后血缘下游应重跑")
    status = {p["phase"]: p["status"] for p in result["phases"]}
    c8 = read_json(run_dir() / "C8.json")
    refreshed = all(c8["fingerprints"].get(p) == fingerprint_file(ROOT / p)
                    for p in c8["artifact_paths"])
    ok = (status["collect"] == "skipped" and status["screen"] == "accepted"
          and status["organize"] == "accepted" and status["publish"] == "accepted"
          and refreshed and st is not None and st.status == "accepted")
    return verdict(ok, "上游变更触发血缘重跑，回执指纹同步刷新")


def mode_crash() -> int:
    """畸形产物必须落成 failed 并留痕，不得崩溃。"""
    seed()
    (run_dir() / "C4.json").write_text("{not json", encoding="utf-8")
    try:
        result = runner.orchestrate(RUN_ID, ATTEMPT)
    except Exception as exc:  # noqa: BLE001
        return verdict(False, f"畸形产物导致未捕获异常：{type(exc).__name__}: {exc}")
    st = S.load_state(RUN_ID, ATTEMPT)
    ok = (result["stopped_at"] == "verify" and st is not None
          and st.status == "failed"
          and (run_dir() / "state.json").exists()
          and (run_dir() / "orchestrate.json").exists()
          and (run_dir() / "failures.jsonl").exists())
    return verdict(ok, "畸形产物落成 failed，状态与判定证据齐全")


def mode_theme(theme: str, scope: str) -> int:
    """任意主题：按 profile 与快照造 run，验证零代码接入。"""
    run_id = f"verify-{theme}"
    data, target = theme_payloads(theme, scope or "global/baseline", run_id)
    if target.exists():
        for item in sorted(target.iterdir()):
            if item.is_file():
                item.unlink()
    target.mkdir(parents=True, exist_ok=True)
    for name, payload in data.items():
        write_json(target / f"{name}.json", payload)
    print(f"[seed] {target} 已写入 C0–C7（主题 {theme}，合成样本）")
    result = runner.orchestrate(run_id, ATTEMPT)
    print(f"=== theme {theme}：应全 accepted ===")
    for item in result["phases"]:
        print(f"  {item['phase']:<9} {item['status']:<9} {' '.join(item.get('problems', []))}")
    st = S.load_state(run_id, ATTEMPT)
    publish = next((p for p in result["phases"] if p["phase"] == "publish"), {})
    ok = (result["stopped_at"] is None and st is not None and st.status == "accepted"
          and all(p["status"] == "accepted" for p in result["phases"])
          and publish.get("synthesized"))
    return verdict(ok, f"主题 {theme} 八阶段全 accepted 且回执由调度器合成（零代码接入）")


def _write_ticket(run: Path, *, status: str = "approved",
                  domain: str = "imf.org") -> str:
    """模拟人工裁定：写入一张补证工单，返回 ticket_id。"""
    from engine.tools import retrieval as R

    gap = R.Gap(gap_id="economy/global/macro-outlook#e2e", kind="缺独立官方源")
    ticket = R.issue_ticket(gap, "economy", "2026-12", [domain])
    if status != "planned":
        R.approve_ticket(ticket, domain=domain, allowed=True)
    R.save_tickets(run / "retrieval_tickets.json", [ticket])
    return ticket.ticket_id


def mode_gap() -> int:
    """缺口驱动定向补证：签发闭环 + 获批放行 + 未获批/越域拦截。"""
    # (1) 核验被拦时自动签发受控工单（仅在白名单内定向，不放宽来源）
    seed()
    c4 = read_json(run_dir() / "C4.json")
    c4["claims"][0]["level_basis"]["domain"] = "example-gossip.com"
    write_json(run_dir() / "C4.json", c4)
    result, st = report("gap/block：坏证据停在 verify 并签发定向工单")
    issued = list(result.get("issued_tickets") or [])
    ticket_path = run_dir() / "retrieval_tickets.json"
    ok_block = (result["stopped_at"] == "verify" and st is not None
                and st.status == "failed" and ticket_path.exists() and issued)
    print(f"[gap] 签发工单：{issued}")

    # (2) 获批且同域 → 放行
    seed()
    tid = _write_ticket(run_dir(), status="approved")
    c4 = read_json(run_dir() / "C4.json")
    c4["claims"][0]["ticket_id"] = tid
    write_json(run_dir() / "C4.json", c4)
    result, st = report("gap/approved：获批工单佐证应放行")
    ok_pass = (result["stopped_at"] is None and st is not None
               and st.status == "accepted")

    # (3) 未获批 → G2 拦
    seed()
    tid = _write_ticket(run_dir(), status="planned")
    c4 = read_json(run_dir() / "C4.json")
    c4["claims"][0]["ticket_id"] = tid
    write_json(run_dir() / "C4.json", c4)
    result, st = report("gap/planned：未获批工单不得佐证")
    ok_planned = (result["stopped_at"] == "verify" and st is not None
                  and st.status == "failed")

    # (4) 越域 → G2 拦
    seed()
    tid = _write_ticket(run_dir(), status="approved", domain="imf.org")
    c4 = read_json(run_dir() / "C4.json")
    c4["claims"][0]["level_basis"]["domain"] = "worldbank.org"
    c4["claims"][0]["ticket_id"] = tid
    write_json(run_dir() / "C4.json", c4)
    result, st = report("gap/cross：来源域超出工单定向范围应拦")
    ok_cross = (result["stopped_at"] == "verify" and st is not None
                and st.status == "failed")

    if ok_block and ok_pass and ok_planned and ok_cross:
        print("NOTE  gap 结束时会留下失败 run，`python -m engine verify` 将因 run_products")
        print("      复验报 FAIL；执行 cleanup 后恢复全绿。")
    return verdict(ok_block and ok_pass and ok_planned and ok_cross,
                   "缺口补证闭环：签发/获批放行/未批拦截/越域拦截")


def mode_cleanup() -> int:
    base = ROOT / "runtime" / "agent"
    removed = 0
    targets = sorted(base.glob("verify-*")) if base.exists() else []
    for rid in targets:
        if not rid.is_dir():
            continue
        for attempt in sorted(rid.iterdir()):
            if attempt.is_dir():
                for item in sorted(attempt.iterdir()):
                    if item.is_file():
                        item.unlink()
                        removed += 1
    print(f"[cleanup] 已删除 {removed} 个演示文件（verify-*）")
    return 0


def mode_doctor() -> int:
    import subprocess
    code = subprocess.run([sys.executable, "-m", "engine.tools.gates"],
                          cwd=str(ROOT)).returncode
    dirty = subprocess.run(["git", "status", "--short"], cwd=str(ROOT),
                           capture_output=True, text=True).stdout.strip()
    print(f"[doctor] gates exit={code}；脏文件数={len(dirty.splitlines()) if dirty else 0}")
    if dirty:
        print(dirty)
    return 0 if code == 0 else 1


MODES = {"doctor": mode_doctor, "happy": mode_happy, "resume": mode_resume,
         "tamper": mode_tamper, "lineage": mode_lineage, "crash": mode_crash,
         "block": mode_block, "gap": mode_gap, "cleanup": mode_cleanup}


def main() -> int:
    argv = list(sys.argv[1:])
    mode = argv[0] if argv else ""
    if mode == "theme":
        if len(argv) < 2:
            print(__doc__)
            return 2
        return mode_theme(argv[1], argv[2] if len(argv) > 2 else "")
    if mode not in MODES:
        print(__doc__)
        return 2
    return MODES[mode]()


if __name__ == "__main__":
    raise SystemExit(main())
