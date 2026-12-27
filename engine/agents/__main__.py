"""Agent 运行时 CLI。

用法：
    python -m engine.agents --selftest           # 契约离线自检（无需 LLM/crewai）
    python -m engine.agents --store-test         # 存储幂等与确定性自检
    python -m engine.agents --tools-test         # 工具层离线自检
    python -m engine.agents --rehearsal          # 无端点演练（合成样本走完整管线）
    python -m engine.agents run --brief <path>   # 真实 kickoff（需外部 LLM 端点）
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _selftest() -> int:
    from engine.agents.contracts import self_test

    return self_test()


def _store_test() -> int:
    from engine.agents.store import self_test

    return self_test()


def _tools_test() -> int:
    from engine.agents.tools import self_test

    return self_test()


def _rehearsal(brief_path: str | None = None) -> int:
    from engine.agents.rehearsal import run_rehearsal

    brief = None
    if brief_path:
        brief = json.loads(Path(brief_path).read_text(encoding="utf-8"))
    result = run_rehearsal(brief)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["reviewer"]["passed"] and result["pipeline"]["verdict"] == "pass" else 1


def _run(brief_path: str) -> int:
    try:
        from engine.agents.crew import run_brief
    except ImportError as exc:
        print(
            f"[FAIL] 无法加载 agent 运行时：{exc}\n"
            "请确认已安装 crewai 等依赖（阶段③），且当前环境具备 LLM 配置。"
        )
        return 2
    return run_brief(brief_path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="engine.agents")
    parser.add_argument("--selftest", action="store_true", help="契约离线自检（无需 LLM/crewai）")
    parser.add_argument("--store-test", action="store_true", help="存储幂等与确定性自检")
    parser.add_argument("--tools-test", action="store_true", help="工具层离线自检")
    parser.add_argument("--rehearsal", action="store_true", help="无端点演练：合成样本走完整管线（IDE 模型通道）")
    parser.add_argument("--rehearsal-brief", default=None, help="可选：JSON 文件指定演练 brief（theme/region/category/period/cycle）")
    sub = parser.add_subparsers(dest="cmd")
    run_p = sub.add_parser("run", help="执行一次报告生产流程")
    run_p.add_argument("--brief", required=True, help="任务简报文件路径")
    args = parser.parse_args(argv)

    if args.selftest:
        return _selftest()
    if args.store_test:
        return _store_test()
    if args.tools_test:
        return _tools_test()
    if args.rehearsal:
        return _rehearsal(args.rehearsal_brief)
    if args.cmd == "run":
        return _run(args.brief)
    parser.error("需要 --selftest / --store-test / --tools-test / --rehearsal 或 run --brief <path>")


if __name__ == "__main__":
    sys.exit(main())
