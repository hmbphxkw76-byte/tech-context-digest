"""聚合验证入口（``--verify``）：一条命令跑全部自检并汇总结果。

设计取舍（arena 结论）：以聚合单命令为主入口、保留分项命令用于定位问题；
演练默认不并入聚合（会写 runtime），由 ``--with-rehearsal`` 显式加入。
"""
from __future__ import annotations

import time
from typing import Callable

from engine.agents import artifact_audit, contracts, crew, orchestrator, store, tools

_BASE_CHECKS: tuple[tuple[str, str, Callable[[], int]], ...] = (
    ("contracts", "契约 P1–P7（引用闭合 + 等级上限）", contracts.self_test),
    ("store", "存储幂等与字节确定性", store.self_test),
    ("tools", "工具层离线自检", tools.self_test),
    ("orchestrator", "编排与回退语义", orchestrator.self_test),
    ("crew", "装配与 reviewer 反馈接线", crew.self_test),
    ("artifacts", "存量产物身份与契约闭合", artifact_audit.self_test),
)


def run_all(with_rehearsal: bool = False) -> dict:
    """按序执行各项自检；返回 ``{"passed": bool, "results": [...]}``。"""
    checks = list(_BASE_CHECKS)
    if with_rehearsal:
        from engine.agents import rehearsal

        checks.append(("rehearsal", "端到端管道演练（合成样本）", rehearsal.self_test))

    results = []
    for name, desc, fn in checks:
        started = time.perf_counter()
        error = None
        try:
            code = fn()
            code = 0 if code is None else int(code)
        except Exception as exc:  # noqa: BLE001 - 汇总层必须兜住任何断言失败
            code = 1
            error = f"{type(exc).__name__}: {exc}"
        elapsed_ms = round((time.perf_counter() - started) * 1000, 1)
        results.append({"name": name, "desc": desc, "ok": code == 0,
                        "elapsed_ms": elapsed_ms, "error": error})

    passed = all(item["ok"] for item in results)
    print("== engine.agents 验证 ==")
    for item in results:
        mark = "OK  " if item["ok"] else "FAIL"
        line = f"[{mark}] {item['name']:<14} {item['desc']} ({item['elapsed_ms']}ms)"
        if item["error"]:
            line += f" -> {item['error']}"
        print(line)
    print(f"== {'全部通过' if passed else '存在失败'}"
          f"（{sum(item['ok'] for item in results)}/{len(results)}） ==")
    return {"passed": passed, "results": results}


def self_test() -> int:
    outcome = run_all(with_rehearsal=False)
    assert outcome["passed"], outcome
    print("[OK] 聚合验证自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
