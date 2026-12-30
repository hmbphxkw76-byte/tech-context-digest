"""编排状态机的不变量穷举（形式化规格见 docs/Pipeline.tla，v3）。

TLC 工具链已工程化：engine/verification/tlc.py 从官方源按需拉取 tla2tools.jar
正向复核本规格，并以本模块的 BFS 结果交叉对账（可达状态集合必须一致）。
改模型必须同步三处：Pipeline.tla / 本文件 / tlc.py。

v3 相对 v2：区分「历史验收 accepted」与「本轮过门 round」。
重跑时一个历史已验收的阶段在本轮失败是合法的（failures.jsonl 记录的就是它），
v2 混用两者而产出伪违规；v3 用 round 分开后，NoFailAfterRoundPass 才是真性质。
"""
from __future__ import annotations

from collections import deque

PHASES = 8

INVARIANTS = {
    "TypeOK": lambda s: (0 <= s[0] <= s[1] < PHASES          # travel <= phase
                         and isinstance(s[2], bool) and isinstance(s[3], bool)
                         and all(0 <= i < PHASES for i in s[4])
                         and all(0 <= i < PHASES for i in s[5])
                         and all(0 <= i < PHASES for i in s[6])),
    # 最强安全性质：遍历位标之前的所有阶段必须都已验收（不得跨越未验收阶段）
    "PrefixAccepted": lambda s: all(j in s[4] for j in range(s[0])),
    # 验收必以过门为前提
    "GateBeforeAccept": lambda s: s[4] <= s[5],
    # 本轮过门的阶段必然已验收（复用跳过的阶段不计入本轮）
    "RoundSubsetAccepted": lambda s: s[6] <= s[4],
    # 终态只能从 publish 阶段到达
    "TerminalNeedsPublish": lambda s: (not s[2]) or
                                      (s[1] == PHASES - 1 and (PHASES - 1) in s[4]),
    # 本轮未通过某阶段却记为失败，属矛盾
    "NoFailAfterRoundPass": lambda s: (not s[3]) or (s[0] not in s[6]),
    # 失败是终态之一：不再走向 done
    "FailIsTerminal": lambda s: (not s[3]) or (not s[2]),
}


def successors(state: tuple) -> list[tuple]:
    """对应 .tla 的 Next：Advance / Skip / Fail / Restart / Finish。"""
    travel, phase, done, failed, accepted, gates, round_ = state
    if failed:
        return []
    if done:                                   # Restart
        return [(0, phase, False, False, accepted, gates, frozenset())]
    out = []
    for i in range(PHASES - 1):
        if i != travel:
            continue
        if i == phase:                         # Advance
            out.append((i + 1, i + 1, False, False,
                        accepted | {i}, gates | {i}, round_ | {i}))
        elif i in accepted and i in gates:     # Skip（续跑复用，不计入本轮）
            out.append((i + 1, phase, False, False, accepted, gates, round_))
        out.append((travel, phase, False, True, accepted, gates, round_))   # Fail
    if travel == PHASES - 1 and phase == PHASES - 1:                        # Finish
        out.append((travel, phase, True, False,
                    accepted | {PHASES - 1}, gates | {PHASES - 1},
                    round_ | {PHASES - 1}))
    return out


def _key(state: tuple) -> tuple:
    return (state[0], state[1], state[2], state[3],
            frozenset(state[4]), frozenset(state[5]), frozenset(state[6]))


def explore() -> tuple[int, int, list[tuple[str, tuple]]]:
    """返回（可达状态数, 转移边数, 违例清单）。"""
    start = (0, 0, False, False, frozenset(), frozenset(), frozenset())
    seen = {_key(start)}
    queue = deque([(start, ())])
    edges = 0
    violations: list[tuple[str, tuple]] = []
    while queue:
        state, path = queue.popleft()
        for name, check in INVARIANTS.items():
            if not check(state):
                violations.append((name, state))
        for nxt in successors(state):
            edges += 1
            key = _key(nxt)
            if key not in seen:
                seen.add(key)
                queue.append((nxt, path + (state,)))
    return len(seen), edges, violations


def self_test() -> int:
    # 与真实阶段表对账：抽象模型的 PHASES 必须等于调度器阶段数，
    # 否则 TLC/穷举验证的是另一台机器（形式化背书退化为自洽性检查）。
    from engine.scheduler.phases import PHASES as REAL_PHASES
    names = [row[0] for row in REAL_PHASES]
    assert len(REAL_PHASES) == PHASES, (
        f"模型阶段数 {PHASES} 与 engine.scheduler.phases.PHASES（{len(REAL_PHASES)}）不一致")
    assert names[-1] == "publish", names

    states, edges, violations = explore()
    assert not violations, f"状态机不变量被违反：{violations[:3]}"
    assert states >= PHASES + 2, f"可达状态数异常偏少：{states}"
    assert edges >= states - 1, "转移边数不应少于生成树规模"

    # 反向用例：不变量必须真的能抓到越界行为
    assert not INVARIANTS["PrefixAccepted"]((2, 5, False, False,
                                             frozenset({1}), frozenset({1}),
                                             frozenset())), "跨越未验收阶段未被识别"
    assert not INVARIANTS["GateBeforeAccept"]((1, 3, False, False,
                                               frozenset({2}), frozenset(),
                                               frozenset())), "缺门验收未被识别"
    assert not INVARIANTS["RoundSubsetAccepted"]((1, 3, False, False,
                                                  frozenset({1}), frozenset({1}),
                                                  frozenset({2}))), "本轮过门超出验收未被识别"
    assert not INVARIANTS["NoFailAfterRoundPass"]((2, 5, False, True,
                                                   frozenset({2}), frozenset({2}),
                                                   frozenset({2}))), \
        "本轮已过门却记失败未被识别"
    print(f"[OK] 状态机不变量穷举通过（可达状态 {states}，转移边 {edges}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
