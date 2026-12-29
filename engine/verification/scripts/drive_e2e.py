"""tech-context-digest 端到端验证驱动（合成样本，不冒充真实统计）。

用法：
  python drive_e2e.py doctor      # 前置检查：门禁＋工作区状态
  python drive_e2e.py happy       # 造 C0-C7 合成 run，首轮 orchestrate
  python drive_e2e.py resume      # 再跑一轮，期望全 skipped
  python drive_e2e.py tamper      # 改 C4 后再跑，期望仅 verify 重跑
  python drive_e2e.py block       # 坏证据应停在 verify 且 state=failed
  python drive_e2e.py cleanup     # 删除演示 run 产物（只删 runtime/agent/verify-e2e/）

判据（脚本以退出码表达）：
  happy   八阶段全 accepted，publish.synthesized=true，state=accepted
  resume  八阶段全 skipped，stopped_at=None
  tamper  verify=accepted，其余 skipped
  block   stopped_at=verify，state=failed，failures.jsonl 存在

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
from engine.tools.fingerprint import fingerprint_file  # noqa: E402

RUN_ID = "verify-e2e"
ATTEMPT = 1
SNAP_REL = "data/raw/economy/global/macro-outlook/imf-weo-2026-04.md"
ANCHOR = "World Economic Outlook, April 2026: Global Economy in the Shadow of War"
SENTENCE = "IMF 4 月 WEO 将全球增长置于战争阴影之下。"


def run_dir() -> Path:
    return S.run_dir(RUN_ID, ATTEMPT)


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def payloads() -> dict[str, dict]:
    digest = fingerprint_file(ROOT / SNAP_REL)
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
               "sections": [{"title": "读数",
                             "sentences": [{"text": SENTENCE, "refs": ["clm-imf-1"]}]}],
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
    result, _ = report("resume：应全 skipped")
    ok = (result["stopped_at"] is None
          and all(p["status"] == "skipped" for p in result["phases"]))
    return verdict(ok, "八阶段全部复用验收，无重跑")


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
    basis = c4["claims"][0]["level_basis"]
    basis["domain"] = "random-blog.example"
    basis["archive_hash"] = "deadbeef"
    c4["claims"][0]["self_level"] = "single_source"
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


def mode_cleanup() -> int:
    target = run_dir()
    removed = 0
    if target.exists():
        for item in sorted(target.iterdir()):
            if item.is_file():
                item.unlink()
                removed += 1
    print(f"[cleanup] 已删除 {removed} 个演示文件；{target} 无残留")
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
         "block": mode_block, "cleanup": mode_cleanup}


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in MODES:
        print(__doc__)
        return 2
    return MODES[mode]()


if __name__ == "__main__":
    raise SystemExit(main())
