"""存量产物审计：把 ``runtime/agent/*`` 的身份与契约闭合纳入机器校验。

``--verify`` 此前只跑离线自检，从不读存量 run——于是 P7 身份错位、指纹漂移、
引用断裂等真实污染可以长期不影响绿灯。本模块补上「产物层」这一维。

判定口径：
- 以下划线开头的目录（``_hold_*``）= 人工恢复 / 隔离区，跳过；
- 仅有 ``manifest.json`` 而无 ``P6.json`` 的目录 = 历史或空跑残留，记入
  ``legacy``，不算失败（多为旧哈希口径时期留下的空目录）；
- 有 ``P6.json`` 的 run：``manifest.run_id`` / ``P7.run_id`` 必须等于目录名，
  ``check_draft`` 必须通过，``P7`` 指纹必须与实际文件（CRLF 归一后）一致。
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from engine.agents import store, tools

REPO_ROOT = store.RUNTIME_ROOT.parents[1]


def _fingerprint(path: Path) -> str | None:
    try:
        return tools.fingerprint(path)
    except OSError:
        return None


def audit_runs(root: Path | None = None) -> dict[str, Any]:
    """扫描 run 目录，返回 ``{ok, runs, legacy, skipped, problems}`。"""
    base = Path(root) if root else store.RUNTIME_ROOT
    runs: list[str] = []
    legacy: list[str] = []
    skipped: list[str] = []
    problems: list[str] = []

    if not base.exists():
        return {"ok": True, "runs": runs, "legacy": legacy,
                "skipped": skipped, "problems": problems}

    for directory in sorted(p for p in base.iterdir() if p.is_dir()):
        name = directory.name
        if name.startswith("_"):
            skipped.append(name)
            continue

        manifest_path = directory / "manifest.json"
        if not manifest_path.exists():
            problems.append(f"{name}: 缺 manifest.json")
            continue
        try:
            manifest = store.read_json(manifest_path)
        except (OSError, ValueError) as exc:
            problems.append(f"{name}: manifest 无法解析（{exc}）")
            continue
        if manifest.get("run_id") != name:
            problems.append(
                f"{name}: manifest.run_id={manifest.get('run_id')!r} 与目录名不符")

        if not (directory / "P6.json").exists():
            legacy.append(name)
            continue
        runs.append(name)

        verdict = tools.check_draft(name, runtime_root=directory)
        problems.extend(f"{name}: {item}" for item in verdict["problems"])

        receipt_path = directory / "P7.json"
        if not receipt_path.exists():
            problems.append(f"{name}: 缺 P7 发布回执")
            continue
        try:
            receipt = store.read_json(receipt_path)
        except (OSError, ValueError) as exc:
            problems.append(f"{name}: P7 无法解析（{exc}）")
            continue
        if receipt.get("run_id") != name:
            problems.append(f"{name}: P7.run_id={receipt.get('run_id')!r} 与目录名不符")
        for rel, expected in (receipt.get("fingerprints") or {}).items():
            target = REPO_ROOT / rel
            actual = _fingerprint(target) if target.is_file() else None
            if actual is None:
                problems.append(f"{name}: P7 指纹指向不存在的产物 {rel}")
            elif actual != expected:
                problems.append(f"{name}: P7 指纹与实际文件不符 {rel}")

    return {"ok": not problems, "runs": runs, "legacy": legacy,
            "skipped": skipped, "problems": problems}


def self_test() -> int:
    """构造正常 / 身份错位 / 缺 P7 / legacy / 隔离区的样本，验证判定边界。"""
    import shutil
    import tempfile

    from engine.agents import rehearsal

    temp_root = Path(tempfile.mkdtemp(prefix="agent-audit-test-"))
    try:
        # 正常 run：复用演练样本（合成但结构完整）。
        good = rehearsal.run_rehearsal(root=temp_root)
        assert good["reviewer"]["passed"], good

        # 身份错位：篡改 P7.run_id。
        broken_id = rehearsal.run_rehearsal(
            brief={"theme": "economy", "region": "dubai", "category": "apartment",
                   "period": "2026-11", "cycle": "monthly"},
            root=temp_root)
        broken_dir = temp_root / broken_id["run_id"]
        receipt = store.read_json(broken_dir / "P7.json")
        receipt["run_id"] = "deadbeefdead"
        store.write_json(broken_dir / "P7.json", receipt)

        # legacy：仅 manifest。
        store.ensure_run("l" * 16, "g" * 16, root=temp_root)

        # 隔离区：下划线开头应被跳过（内容故意缺失）。
        hold = temp_root / "_hold_deadbeef_ir"
        hold.mkdir(parents=True, exist_ok=True)

        outcome = audit_runs(temp_root)
        assert not outcome["ok"], outcome
        joined = "\n".join(outcome["problems"])
        assert "deadbeefdead" in joined, joined
        assert any(name.startswith("_hold_") for name in outcome["skipped"]), outcome
        assert len(outcome["legacy"]) == 1, outcome

        repo = audit_runs()
        assert repo["ok"], f"存量产物审计未通过：{repo['problems']}"
        print(f"[OK] 存量产物审计自检通过：样本判定正确；当前 {len(repo['runs'])} 个"
              f" run 均身份一致、契约闭合、指纹相符")
        return 0
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(self_test())
