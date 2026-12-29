"""运行状态与幂等：state.json 持久化，attempt 版本化。

依据 engine/docs/rebuild-blueprint.md §13.2。resume 条件为 status=accepted
且当前契约哈希与 state 记录一致。
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNTIME_ROOT = ROOT / "runtime" / "agent"


def run_dir(run_id: str, attempt: int = 1) -> Path:
    return RUNTIME_ROOT / run_id / str(attempt)


@dataclass
class RunState:
    run_id: str
    attempt: int
    phase: str
    status: str                       # planned | running | accepted | failed | escalated
    contract_hash: str = ""
    evidence_count: int = 0
    updated_at: str = ""
    history: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "RunState":
        return cls(**data)


def load_state(run_id: str, attempt: int = 1) -> RunState | None:
    path = run_dir(run_id, attempt) / "state.json"
    if not path.exists():
        return None
    return RunState.from_dict(json.loads(path.read_text(encoding="utf-8")))


def save_state(state: RunState) -> Path:
    path = run_dir(state.run_id, state.attempt) / "state.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state.to_dict(), ensure_ascii=False, indent=2),
                    encoding="utf-8")
    return path


def contract_hash(contract: dict) -> str:
    blob = json.dumps(contract, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def stage_record(state: RunState, phase: str) -> dict | None:
    """读取该阶段上次验收时登记的记录（产物哈希＋上游输入血缘哈希）。"""
    for item in state.history:
        if item.get("phase") == phase:
            return item
    return None


def resumed(state: RunState | None, current_hash: str, phase: str | None = None,
            inputs_hash: str | None = None) -> bool:
    """已验收、产物哈希未变、且上游输入血缘未变才可跳过。

    任一条件缺失或不等即失效——宁可重跑，不可错跳。
    """
    if not (state and state.status == "accepted"):
        return False
    if phase is None:
        return True
    recorded = stage_record(state, phase)
    if not recorded or recorded.get("contract_hash") != current_hash:
        return False
    if inputs_hash is None:
        return False
    return recorded.get("inputs_hash") == inputs_hash


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        global RUNTIME_ROOT
        original = RUNTIME_ROOT
        RUNTIME_ROOT = Path(tmp)
        try:
            state = RunState(run_id="r1", attempt=1, phase="screen", status="running")
            save_state(state)
            assert load_state("r1", 1).phase == "screen"
            assert not resumed(load_state("r1", 1), "x")
            state.status = "accepted"
            state.history = [{"phase": "screen", "contract_hash": "h1",
                              "inputs_hash": "in1"}]
            save_state(state)
            loaded = load_state("r1", 1)
            assert resumed(loaded, "h1", "screen", "in1")
            assert not resumed(loaded, "h1", "screen"), "缺血缘哈希不得跳过"
            assert not resumed(loaded, "h1", "screen", "in2"), "上游变更不得复用验收"
            assert not resumed(loaded, "h1", "verify", "in1"), "未验收阶段不得跳过"
            assert not resumed(loaded, "h2", "screen", "in1"), "产物变更不得复用验收"
            loaded.history = [{"phase": "screen", "contract_hash": "h1"}]
            assert not resumed(loaded, "h1", "screen", "in1"), "旧格式登记不得复用"
        finally:
            RUNTIME_ROOT = original
    print("[OK] 状态机自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
