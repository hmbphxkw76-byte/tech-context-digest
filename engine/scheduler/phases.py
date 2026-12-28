"""契约链的由弱到强必经点：执行阶段与验收门绑定关系。

由 architect 在编码前定稿，是 plan.py 与 runner.py 的唯一事实源。
"""
from __future__ import annotations

# (phase_id, unit, input_contracts, output_contract, gate)
# gate 为空表示该阶段无独立门，跟随下一阶段的门判定。
PHASES: tuple[tuple[str, str, tuple[str, ...], str, str], ...] = (
    ("collect", "collector", ("C0",), "C1", ""),
    ("screen", "screener", ("C1",), "C2", "G1"),
    ("organize", "organizer", ("C2",), "C3", ""),
    ("verify", "verifier", ("C3",), "C4", "G2"),
    ("analyze", "analyst", ("C4",), "C5", "G3"),
    ("author", "author", ("C5",), "C6", "G4"),
    ("present", "presenter", ("C6",), "C7", "G5"),
    ("publish", "scheduler", ("C7",), "C8", ""),
)

UNIT_ORDER = tuple(phase[1] for phase in PHASES)
