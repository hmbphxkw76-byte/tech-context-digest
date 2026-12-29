"""平台 CLI 入口：python -m engine <command>。

命令：
  --verify                     聚合门禁
  plan --brief <path>          生成执行单（不落 runtime）
  orchestrate --run-id <id>    按阶段门推进既有产物
  rehearse                     合成样本演练
  review --register <run_dir>      登记本次 run 的预测
  review --reconcile <dir>        召回待判定预测与候选证据
  review --decide <log> <id> <confirmed|refuted>  记录人工判定
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from engine.scheduler import plan as sched_plan
from engine.scheduler import runner


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--verify", "-v"):
        argv = ["verify", *argv[1:]]
    parser = argparse.ArgumentParser(prog="engine")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify", help="聚合门禁")
    p = sub.add_parser("plan")
    p.add_argument("--brief", required=True)
    o = sub.add_parser("orchestrate")
    o.add_argument("--run-id", required=True)
    o.add_argument("--attempt", type=int, default=1)
    sub.add_parser("rehearse")
    r = sub.add_parser("review", help="复盘闭环：登记／召回／判定")
    r.add_argument("--register")
    r.add_argument("--reconcile")
    r.add_argument("--decide", nargs=3, metavar=("LOG", "ID", "VERDICT"))
    r.add_argument("--refs", default="")
    r.add_argument("--by", default="human")

    args = parser.parse_args(argv)
    if args.cmd == "verify":
        from engine.verify import run_all
        return 0 if run_all()["passed"] else 1
    if args.cmd == "plan":
        brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
        print(json.dumps(sched_plan.build_plan(brief), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "orchestrate":
        report = runner.orchestrate(args.run_id, args.attempt)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report.get("stopped_at") is None else 1
    if args.cmd == "rehearse":
        result = runner.rehearsal()
        print(json.dumps(result, ensure_ascii=False))
        return 0 if result["clean"] and result["blocked_at_G2"] else 1
    if args.cmd == "review":
        from engine.tools import review
        if args.register:
            print(review.register(Path(args.register)))
            return 0
        if args.reconcile:
            print(json.dumps(review.reconcile(Path(args.reconcile)),
                             ensure_ascii=False, indent=2))
            return 0
        if args.decide:
            log, decision_id, verdict = args.decide
            refs = [x for x in args.refs.split(",") if x]
            ok = review.decide(Path(log), decision_id, verdict, refs, by=args.by)
            print("ok" if ok else "未找到待判定条目")
            return 0 if ok else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
