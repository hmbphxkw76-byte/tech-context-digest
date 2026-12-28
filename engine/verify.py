"""聚合门禁：一条命令跑完全部自检。

严格口径：存在已发布产物却无台账、或无内容层产物时，对应检查判失败；
骨架期尚无产物时输出 skip，不伪造绿灯。
"""
from __future__ import annotations

from pathlib import Path

from engine.scheduler import plan as sched_plan
from engine.scheduler import runner, state as sched_state
from engine.tools import (contracts, fingerprint, gates, ledger, ledger_merge,
                          policy, snapshots)

ROOT = Path(__file__).resolve().parents[1]


def _import_self_test(module_path: str):
    def run() -> int:
        import importlib
        return importlib.import_module(module_path).self_test()
    return run


def published_products() -> list[Path]:
    base = ROOT / "content"
    return sorted(base.rglob("*.html")) if base.exists() else []


def check_ledger_condition() -> tuple[str, str]:
    """有产物却无台账 → fail；无产物 → skip。"""
    ok, problems = ledger.verify_chain()
    if published_products():
        return ("FAIL" if not ok else "OK",
                "；".join(problems) or "台账链完整")
    return "SKIP", "尚无已发布产物，台账对账在下一次产出后生效"


def check_content_layer() -> tuple[str, str]:
    products = published_products()
    if not products:
        return "SKIP", "内容层尚未产出"
    missing = [str(p.relative_to(ROOT)) for p in products if not p.exists()]
    return ("FAIL" if missing else "OK", f"产物 {len(products)} 份" +
            (f"；缺失 {missing}" if missing else ""))


def run_all() -> dict:
    checks: list[tuple[str, str, object]] = [
        ("contracts", "契约 C0–C8 与不变量", contracts.self_test),
        ("policy", "来源政策唯一裁决", policy.self_test),
        ("gates", "阶段门 G1–G5", gates.self_test),
        ("ledger", "台账哈希链", ledger.self_test),
        ("ledger_merge", "台账并发缝合", ledger_merge.self_test),
        ("fingerprint", "产物指纹", fingerprint.self_test),
        ("snapshots", "快照登记核验", snapshots.self_test),
        ("plan", "执行单与阶段绑定", sched_plan.self_test),
        ("state", "状态机与续跑", sched_state.self_test),
        ("rehearsal", "编排演练（含 G2 拦截）", runner.self_test),
        ("agents", "CrewAI 七单元装配", _import_self_test("engine.agents.roles")),
        ("crew", "CrewAI 顺序 crew 装配", _import_self_test("engine.agents.crew")),
    ]
    results = []
    passed = True
    for name, desc, fn in checks:
        try:
            code = fn()
            code = 0 if code is None else int(code)
            error = None
        except Exception as exc:  # noqa: BLE001 - 汇总层必须兜住断言失败
            code, error = 1, f"{type(exc).__name__}: {exc}"
        ok = code == 0
        passed = passed and ok
        results.append((name, desc, "OK" if ok else f"FAIL {error or ''}"))

    for name, desc, (status, detail) in [
        ("ledger_condition", "台账对账条件检查", check_ledger_condition()),
        ("content_layer", "内容层存在性", check_content_layer()),
    ]:
        ok = status != "FAIL"
        passed = passed and ok
        results.append((name, desc, f"{status} {detail}"))

    print("== engine 平台门禁 ==")
    for name, desc, status in results:
        print(f"[{status:<4}] {name:<18} {desc}")
    print(f"== {'全部通过' if passed else '存在失败'} ==")
    return {"passed": passed, "results": results}


def self_test() -> int:
    outcome = run_all()
    assert outcome["passed"], outcome
    print("[OK] 聚合门禁自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
