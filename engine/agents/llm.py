"""LLM 后端配置（provider 可插拔，环境变量驱动）。

默认走 OpenAI 兼容协议；不在代码中硬编码任何供应商。
未配置齐全时明确报错，不静默降级。
"""
from __future__ import annotations

import os
from dataclasses import dataclass

_ENV_BASE_URL = "CREWAI_LLM_BASE_URL"
_ENV_API_KEY = "CREWAI_LLM_API_KEY"
_ENV_MODEL = "CREWAI_LLM_MODEL"


@dataclass(frozen=True)
class LLMConfig:
    """一次运行使用的模型端点配置。"""

    base_url: str
    api_key: str
    model: str


def load_llm_config() -> LLMConfig:
    """从环境变量读取配置；缺项抛出带缺失清单的 RuntimeError。"""
    values = {
        _ENV_BASE_URL: os.environ.get(_ENV_BASE_URL, "").strip(),
        _ENV_API_KEY: os.environ.get(_ENV_API_KEY, "").strip(),
        _ENV_MODEL: os.environ.get(_ENV_MODEL, "").strip(),
    }
    missing = [name for name, value in values.items() if not value]
    if missing:
        raise RuntimeError(
            "LLM 配置缺失，无法启动真实 kickoff："
            + ", ".join(missing)
            + "。执行策略：优先使用 IDE 内置模型通道；IDE 通道不可用时，再配置外部 "
              "OpenAI 兼容端点（CREWAI_LLM_BASE_URL / CREWAI_LLM_API_KEY / CREWAI_LLM_MODEL）；"
              "端点未就绪时可先跑 python -m engine.agents --rehearsal 做管道演练。"
        )
    return LLMConfig(
        base_url=values[_ENV_BASE_URL],
        api_key=values[_ENV_API_KEY],
        model=values[_ENV_MODEL],
    )


def build_crewai_llm(config: LLMConfig):
    """构造 CrewAI LLM 客户端（延迟导入，未安装 crewai 时给出清晰报错）。"""
    try:
        from crewai import LLM  # type: ignore
    except ImportError as exc:  # pragma: no cover - 依赖未安装时触发
        raise RuntimeError(
            "未安装 crewai，无法构造 LLM 客户端；请先安装依赖（阶段③）"
        ) from exc
    return LLM(model=config.model, base_url=config.base_url, api_key=config.api_key)
