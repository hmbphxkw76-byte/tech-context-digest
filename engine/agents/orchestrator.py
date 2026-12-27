"""编排状态机：固定流水线顺序 + reviewer 回退（≤2 次）+ 前置失败即停。

与具体 agent 运行时解耦：每一步实现为 callable 注入（阶段③接 CrewAI Task）。
语义对应设计基线 §5：
- 顺序固定，不允许 agent 自行改序；
- reviewer 不通过则携 findings 重新调度 writer，最多 2 次；
- 仍失败则 run 标记 blocked，产物停在 P6，不发布；
- 任一阶段失败立即停在该阶段，不产生半成品下游契约。
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

MAX_REVIEW_RETRIES = 2

WRITE_PHASE: tuple[str, ...] = (
    "scope_resolver",
    "collector",
    "normalizer",
    "verifier",
    "analyst",
    "writer",
)
REVIEW_PHASE = "reviewer"
PUBLISH_PHASE = "publisher"
ALL_PHASES: tuple[str, ...] = WRITE_PHASE + (REVIEW_PHASE, PUBLISH_PHASE)


@dataclass
class PipelineContext:
    """贯穿一次运行的上下文（run_id、输入、回退反馈、历史）。"""

    run_id: str = ""
    inputs: dict[str, Any] = field(default_factory=dict)
    feedback: list[str] = field(default_factory=list)
    history: list[dict[str, Any]] = field(default_factory=list)

    def record(self, phase: str, result: dict[str, Any]) -> None:
        self.history.append({"phase": phase, **result})


def run_pipeline(
    steps: dict[str, Callable[[PipelineContext], dict[str, Any]]],
    context: PipelineContext,
    max_review_retries: int = MAX_REVIEW_RETRIES,
) -> dict[str, Any]:
    """执行流水线。

    ``steps[phase](ctx)`` 返回 ``{"status": "ok"|"failed", "payload": Any,
    "problems": [str]}``；返回判定 ``{"verdict": "pass"|"blocked", ...}``。
    """
    attempts: dict[str, int] = {}

    for phase in WRITE_PHASE:
        attempts[phase] = attempts.get(phase, 0) + 1
        result = dict(steps[phase](context))
        result.setdefault("problems", [])
        context.record(phase, result)
        if result["status"] != "ok":
            return _blocked(phase, result["problems"], attempts)

    retries = 0
    while True:
        attempts[REVIEW_PHASE] = attempts.get(REVIEW_PHASE, 0) + 1
        review = dict(steps[REVIEW_PHASE](context))
        review.setdefault("problems", [])
        payload_passed = (review.get("payload") or {}).get("passed")
        # 只认严格的布尔 True：字符串 "false"/"true" 之类的真值陷阱一律视为不通过
        passed = review["status"] == "ok" and payload_passed is True
        context.record(REVIEW_PHASE, {**review, "passed": passed})
        if passed:
            break
        problems = review["problems"] or list((review.get("payload") or {}).get("problems", []))
        retries += 1
        if retries > max_review_retries:
            return _blocked(REVIEW_PHASE, problems, attempts, retries=retries - 1)
        context.feedback = problems
        attempts["writer"] = attempts.get("writer", 0) + 1
        rerun = dict(steps["writer"](context))
        rerun.setdefault("problems", [])
        context.record("writer", {**rerun, "retry": retries})
        if rerun["status"] != "ok":
            return _blocked("writer", rerun["problems"], attempts, retries=retries)

    attempts[PUBLISH_PHASE] = attempts.get(PUBLISH_PHASE, 0) + 1
    publish = dict(steps[PUBLISH_PHASE](context))
    publish.setdefault("problems", [])
    context.record(PUBLISH_PHASE, publish)
    if publish["status"] != "ok":
        return _blocked(PUBLISH_PHASE, publish["problems"], attempts, retries=retries)
    return {"verdict": "pass", "failed_at": None, "problems": [],
            "attempts": attempts, "retries": retries}


def _blocked(phase: str, problems: list[str], attempts: dict[str, int],
             retries: int = 0) -> dict[str, Any]:
    return {"verdict": "blocked", "failed_at": phase, "problems": problems,
            "attempts": attempts, "retries": retries}


def self_test() -> int:
    """离线自检：回退上限、前置失败即停、通过路径与尝试计数。"""
    def make_steps(reviews, writer_fails: bool = False):
        review_iter = iter(reviews)

        def step(phase: str):
            def run(_ctx: PipelineContext) -> dict[str, Any]:
                if phase == "reviewer":
                    return {"status": "ok", "payload": {"passed": next(review_iter)}}
                if phase == "writer":
                    return {
                        "status": "failed" if writer_fails else "ok",
                        "problems": ["writer exploded"] if writer_fails else [],
                    }
                return {"status": "ok", "payload": {}}

            return run

        return {phase: step(phase) for phase in ALL_PHASES}

    first = run_pipeline(make_steps([False, False, True]), PipelineContext())
    assert first["verdict"] == "pass", first
    assert first["attempts"]["writer"] == 3 and first["retries"] == 2, first

    second = run_pipeline(make_steps([False] * 9), PipelineContext())
    assert second["verdict"] == "blocked" and second["failed_at"] == "reviewer", second
    assert second["attempts"]["writer"] == 1 + MAX_REVIEW_RETRIES, second
    assert second["attempts"].get("publisher", 0) == 0, second

    failing = make_steps([True])
    failing["collector"] = lambda _ctx: {"status": "failed", "problems": ["boom"]}
    third = run_pipeline(failing, PipelineContext())
    assert third["verdict"] == "blocked" and third["failed_at"] == "collector", third
    assert third["attempts"].get("writer", 0) == 0, third

    string_false = make_steps([True])
    string_false["reviewer"] = lambda ctx: {"status": "ok", "payload": {"passed": "false"}}
    fourth = run_pipeline(string_false, PipelineContext())
    assert fourth["verdict"] == "blocked", fourth
    assert fourth["attempts"]["writer"] == 1 + MAX_REVIEW_RETRIES, fourth

    print("[OK] 编排状态机自检通过：回退重试上限、前置失败即停、通过路径计数正确")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
