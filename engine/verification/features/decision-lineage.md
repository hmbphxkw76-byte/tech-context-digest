# decision-lineage ｜ 决策件跨期版本链

## 用户视角

同一业务线的连续报告若各自陈述结论，读者无法判断「本期是维持、修正还是推翻上期判断」。
并发会话各自产报告时，同一主题的方向冲突更无机器痕迹可查。

## 现在：决策件可声明跨期立场（蓝图 §9.1，v3.5）

```bash
python -m engine.tools.contracts     # 自检：合法跨期声明 + 四类畸形反例
python -m engine verify              # 判定随 G4 生效（contracts / gates）
```

- `DecisionItem` 增可选字段 `predecessor_decision_id` 与
  `relation_to_predecessor`（`confirmed` / `revised` / `overturned`）。
- `contracts.DecisionItem.validate`：取值受控；给了立场必须给 id、给了 id 必须给立场。
- `contracts.Draft.validate`：同一报告内 predecessor 指向唯一，避免串线。
- 判定路径：`gates.g4_draft` 已逐条调用 `decision.validate()`，无需改 gates。

## 边界（如实登记）

- **语义不外包**：机器只校验结构与取值；「是否真的对应上期结论」由人工清单在签发前核对（签发权在人）。
- 字段**可选**，存量发布物**不回填**；自 v3.5 起新产决策件按主题节拍逐步携带。
- 不做跨报告的语义等价判定（不判断两期结论是否实质矛盾），只做引用闭合与唯一性。
