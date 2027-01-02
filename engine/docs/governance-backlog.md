# 治理 Backlog（不占闭环预算的备查清单）

> 用途：必治审计中**超出检查项级闭集基线**（`engine/run_log/audit_basis.json` 未登记检查项/维度）的发现、
> 增强建议与结构性待办，一律登记在这里，**不入 `governance_gaps.json`、不耗 R1/R2 预算、
> 不阻塞收敛**。基线内欠账才进闭环台账；想把本清单某条纳入闭环，须先扩大基线
> （编辑基线文件并 bump `version`，属架构变更、人工裁定）。
>
> 维护规则：新条目追加一行（发现日期 + 证据 file:line）；已闭环的条目标记日期即可，不删除。

| 日期 | 条目 | 证据 | 性质 |
|---|---|---|---|
| 2027-01-02 | 角标反向未拦：文献表中未被正文引用的孤立编号条目不报 | `engine/tools/report_render.py:477-480` | 增强建议（声明未要求） |
| 2027-01-02 | 主题字面量残留于展示名/顺序、e2e 回归枚举、审计默认回退值 | `engine/tools/build_summary.py:40,75`；`engine/verify.py` e2e 三主题枚举；`engine/tools/evidence_audit.py:31` | 新增主题检查单候选 |
| 2027-01-02 | 独立性三判机器化需 C4 schema 增逐源明细 | 蓝图 §8.3；`engine/tools/contracts.py:68,74` | 架构级变更（台账 accepted_boundary 同步登记） |
| 2027-01-02 | TLA 只验规格与常量、不验代码行为；`retrieval_tickets` 未纳入状态向量 | `engine/docs/Pipeline.tla`、`design-rationale.md:124` | 形式化增强（台账 escalated 同步登记） |
| 2027-01-02 | 历史 43 个 run 的 W1–W8 复核不可复原（原始契约已随 runtime 清理消失） | `data/processed/evidence_audit.json` vs `runtime/agent/` | 历史缺口（机制已保证后续可复算） |
| 2027-01-02 | G2 锚点长度阈值专项：硬拦将波及全部夹具与既有证据，须先定阈值口径 | `engine/tools/gates.py:106-113`；`evidence_audit` W2 | 专项设计（台账 accepted_boundary 同步登记） |
