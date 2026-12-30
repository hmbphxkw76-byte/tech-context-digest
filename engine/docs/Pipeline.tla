---- MODULE Pipeline ----
\* tech-context-digest 编排层的形式化模型 v3：八阶段推进、阶段门、失败即停、续跑复用。
\* 本文件是可读的形式化规格；不变量的可执行穷举见 engine/scheduler/model_check.py。
\* 改动两者之一必须同步另一者。
\*
\* v2 -> v3：区分「历史验收 accepted」与「本轮过门 round」。
\* 重跑时一个历史已验收的阶段在本轮失败是合法的（failures.jsonl 记录的就是这件事），
\* v2 的 NoAcceptAfterFail 混用两者而产生伪违规；v3 用 round 把它们分开。
\*
\* v4（2026-12-30）：新增 PublishRequiresAllGates——发布必须已登记全部阶段门，
\* 形式化原待办「不存在绕过 G2 的路径」；反向用例见 engine/scheduler/model_check.py::bypass_probe
\* （注入「过门不登记 gate」的污染转移，不变量必须拒绝）。

EXTENDS Naturals

VARIABLES travel, phase, done, failed, accepted, gates, round

Phases == 8

Init ==
    /\ travel = 0
    /\ phase = 0
    /\ done = FALSE
    /\ failed = FALSE
    /\ accepted = {}
    /\ gates = {}
    /\ round = {}

\* 首次走到第 i 阶段：过门并验收，推进最远位标
Advance(i) ==
    /\ i = travel
    /\ i = phase
    /\ i < Phases - 1
    /\ done = FALSE
    /\ failed = FALSE
    /\ gates' = gates \union {i}
    /\ accepted' = accepted \union {i}
    /\ round' = round \union {i}
    /\ phase' = i + 1
    /\ travel' = i + 1
    /\ UNCHANGED <<done, failed>>

\* 续跑经过已验收且门记录仍在的阶段：只推进遍历位标，不计入本轮过门
Skip(i) ==
    /\ i = travel
    /\ i < phase
    /\ done = FALSE
    /\ failed = FALSE
    /\ i \in accepted
    /\ i \in gates
    /\ travel' = i + 1
    /\ UNCHANGED <<phase, done, failed, accepted, gates, round>>

\* 失败：停在当前遍历位标
Fail(i) ==
    /\ i = travel
    /\ i < Phases - 1
    /\ done = FALSE
    /\ failed = FALSE
    /\ failed' = TRUE
    /\ UNCHANGED <<travel, phase, done, accepted, gates, round>>

\* 重跑：从头遍历，历史验收与门记录保留，本轮过门清空
Restart ==
    /\ done
    /\ travel' = 0
    /\ round' = {}
    /\ done' = FALSE
    /\ UNCHANGED <<phase, failed, accepted, gates>>

\* 收尾：publish 过门后进入终态
Finish ==
    /\ travel = Phases - 1
    /\ phase = Phases - 1
    /\ done = FALSE
    /\ failed = FALSE
    /\ gates' = gates \union {phase}
    /\ accepted' = accepted \union {phase}
    /\ round' = round \union {phase}
    /\ done' = TRUE
    /\ UNCHANGED <<travel, phase, failed>>

\* 终态自环：失败与完成都是合法终止，不应被 NoDeadlock 判为缺陷
Stay ==
    /\ done \/ failed
    /\ UNCHANGED <<travel, phase, done, failed, accepted, gates, round>>

Next ==
    \/ \E i \in 0..Phases-2 : Advance(i)
    \/ \E i \in 0..Phases-2 : Skip(i)
    \/ \E i \in 0..Phases-2 : Fail(i)
    \/ Restart
    \/ Finish
    \/ Stay

Spec == Init /\ [][Next]_<<travel, phase, done, failed, accepted, gates, round>>

TypeOK ==
    /\ travel \in 0..Phases-1
    /\ phase \in 0..Phases-1
    /\ travel <= phase
    /\ done \in BOOLEAN
    /\ failed \in BOOLEAN
    /\ accepted \subseteq 0..Phases-1
    /\ gates \subseteq 0..Phases-1
    /\ round \subseteq 0..Phases-1

\* 最强安全性质：遍历位标之前的所有阶段必须都已验收（不得跨越未验收阶段）
PrefixAccepted == \A j \in 0..travel-1 : j \in accepted

\* 验收必以过门为前提
GateBeforeAccept == accepted \subseteq gates

\* 本轮过门的阶段必然已验收（复用跳过的阶段不计入本轮）
RoundSubsetAccepted == round \subseteq accepted

\* 终态只能从 publish 阶段到达
TerminalNeedsPublish == done => (phase = Phases - 1) /\ (Phases - 1 \in accepted)

\* 本轮未通过某阶段却记为失败，属矛盾
NoFailAfterRoundPass == failed => travel \notin round

\* 失败是终态之一：不再走向 done
FailIsTerminal == failed => done = FALSE

\* 发布（done）必须已登记全部阶段门（1=G1、3=G2、4=G3、5=G4、6=G5）——短路只放宽升级条件，绕不过任何一道门
PublishRequiresAllGates == done => {1,3,4,5,6} \subseteq gates
====
