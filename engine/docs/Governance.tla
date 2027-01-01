---- MODULE Governance ----
\* tech-context-digest 治理闭环（必治）的形式化模型 v2：收敛性与防无限循环。
\* 本文件是可读的形式化规格；不变量的可执行穷举见
\* engine/verification/governance_model.py（BFS 与 TLC 交叉对账）。
\* 改动两者之一必须同步另一者，并同步 engine/tools/governance.py 的常量。
\*
\* 状态：(phase, round, gap, repeat, red)
\*   gap=1  审计发现未闭项      red=1  最近一次机器校验未通过
\*
\* 命题：只靠自动转移不可能无限进行——
\*   1) 每次推进都消耗轮次预算，达 LIM 后任何自动路径都无路可走，只能升级；
\*      守卫**无条件**生效：「无未闭 gap 但门禁仍红」（red=1）同样受预算约束，
\*       不允许原地空转；
\*   2) 同一问题跨周期复现累计达 RELIM 后不得再自动重开；
\*   3) 自动转移子图无环 ⇒ 不升级人工的运行必有界；
\*   4) 任意非终态都有 escalated 出口。

EXTENDS Naturals

CONSTANTS LIM, RELIM

VARIABLES phase, round, gap, repeat, red

Phases == {"audit", "fix", "verify", "done", "escalated"}

Init ==
    /\ phase = "audit"
    /\ round = 0
    /\ gap = 1
    /\ repeat = 0
    /\ red = 0

\* 审计发现未闭 gap → 进入修复阶段
ToFix ==
    /\ phase = "audit"
    /\ gap = 1
    /\ phase' = "fix"
    /\ UNCHANGED <<round, gap, repeat, red>>

\* 审计确认无未闭 gap → 直接机器校验（结果红/绿非确定）
AuditCheck ==
    /\ phase = "audit"
    /\ gap = 0
    /\ phase' = "verify"
    /\ red' \in {0, 1}
    /\ UNCHANGED <<round, gap, repeat>>

\* 修复前重新评估：回到审计重估方向，消耗同一份步数预算（防 audit↔fix 振荡）
Reassess ==
    /\ phase = "fix"
    /\ round < LIM
    /\ phase' = "audit"
    /\ round' = round + 1
    /\ UNCHANGED <<gap, repeat, red>>

\* 修复：轮次递增且受预算约束；修复是否生效、校验是否转红均为非确定
DoFix ==
    /\ phase = "fix"
    /\ round < LIM
    /\ phase' = "verify"
    /\ gap' \in {0, 1}
    /\ red' \in {0, 1}
    /\ round' = round + 1
    /\ UNCHANGED repeat

\* 机器校验通过且无未闭 gap → 本周期收敛
VerifyOK ==
    /\ phase = "verify"
    /\ gap = 0
    /\ red = 0
    /\ phase' = "done"
    /\ UNCHANGED <<round, gap, repeat, red>>

\* 校验未通过（有未闭 gap，或审计无 gap 但机器判据仍红）→ 回审计继续处理。
\* 这是「轮次预算」真正的约束点：无论哪种成因，都要消耗同一份预算。
VerifyBack ==
    /\ phase = "verify"
    /\ \/ gap = 1
       \/ red = 1
    /\ round < LIM
    /\ phase' = "audit"
    /\ gap' = 1
    /\ red' = 0
    /\ round' = round + 1
    /\ UNCHANGED repeat

\* 跨周期复现：上一周期收敛后同一问题再次出现；累计次数受上限约束
Recur ==
    /\ phase = "done"
    /\ repeat < RELIM
    /\ phase' = "audit"
    /\ gap' = 1
    /\ repeat' = repeat + 1
    /\ round' = 0
    /\ red' = 0

\* 人工升级出口：任意非终态均可升级（兜底，保证不会卡在自动循环里）
Escalate ==
    /\ phase \in {"audit", "fix", "verify"}
    /\ phase' = "escalated"
    /\ UNCHANGED <<round, gap, repeat, red>>

\* 终态自环：收敛与升级都是合法终止
Stay ==
    /\ phase \in {"done", "escalated"}
    /\ UNCHANGED <<phase, round, gap, repeat, red>>

Next ==
    \/ ToFix
    \/ AuditCheck
    \/ Reassess
    \/ DoFix
    \/ VerifyOK
    \/ VerifyBack
    \/ Recur
    \/ Escalate
    \/ Stay

Spec == Init /\ [][Next]_<<phase, round, gap, repeat, red>>

TypeOK ==
    /\ phase \in Phases
    /\ round \in 0..LIM
    /\ gap \in {0, 1}
    /\ repeat \in 0..RELIM
    /\ red \in {0, 1}

\* 单周期轮次不得越界（对应台账 ROUND_LIMIT 的无条件守卫）
RoundBounded == round <= LIM

\* 同一问题累计复现不得越界（对应台账 REPEAT_LIMIT）
RepeatBounded == repeat <= RELIM

\* 收敛时必须无未闭 gap（防止「改完就算完」的假收敛）
DoneClean == phase # "done" \/ gap = 0

\* 收敛必须建立在机器校验通过之上（不得把红当成绿）
DoneMeansGreen == phase # "done" \/ red = 0
====
