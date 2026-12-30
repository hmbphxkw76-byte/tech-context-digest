"""LLM 通道硬约束：IDE 模型不可用即停，不降级。

声明出处：AGENTS.md「LLM 通道」段、engine/docs/rebuild-blueprint.md §13.5。
实现要点：装配真正的 CrewAI crew（会调用 IDE 模型的唯一入口）之前必须通过探测；
探测仅识别宿主会话标记，不读取也不允许外部 ``CREWAI_LLM_*`` 作为替代通路。
"""
from __future__ import annotations

import os

# 宿主会话标记：存在即认为 IDE 子代理/Task 通道在本会话可用
SESSION_MARKERS = ("CATPAW_CONVERSATION_ID", "CATPAW_HOME")


class LlmUnavailable(RuntimeError):
    """IDE 模型通道不可用——按硬性约束必须停止，禁止降级。"""


def require_llm(env: dict[str, str] | None = None,
                markers: tuple[str, ...] = SESSION_MARKERS) -> bool:
    env = os.environ if env is None else env
    if not any(str(env.get(m, "")).strip() for m in markers):
        raise LlmUnavailable(
            "IDE 模型通道不可用（未检测到宿主会话标记）；"
            "按 AGENTS.md 硬性约束停止，不得改用外部 CREWAI_LLM_* 或静默降级")
    return True


def self_test() -> int:
    assert require_llm({"CATPAW_CONVERSATION_ID": "x"})
    try:
        require_llm({})
    except LlmUnavailable:
        pass
    else:
        raise AssertionError("通道缺失时必须抛 LlmUnavailable")
    print("[OK] LLM 通道硬门禁自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
