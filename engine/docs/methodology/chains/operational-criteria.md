# M3　判据可操作化（概念收敛）

> **一句话**：每个等级／阈值／状态都必须有推导与边界判据，没有判据即视为未定义，并尽量编码成类型或 lint。

## 链条

枚举概念 → 写推导 → 写边界判据（什么算、什么不算）→ 编码成类型／lint／schema → 用边界样例回归

## 为什么有效

「来源合规」挡不住「把条件预测写成无条件预测」这类失真（见 `decisions-p5-p6.tsv:6`）。判据不可操作时，门禁只能查形状，查不了语义。可操作判据是把语义问题提前变成机器可判问题的唯一途径。

## 技能组合

| 技能 | 角色 |
|---|---|
| `domain-modeling` | 建立术语表与 ADR，统一概念定义 |
| `correct` | 把重复出现的纠正编码成架构／类型／lint／测试 |
| `principle-type-system-discipline` | 让非法状态不可表示；在边界解析外部数据 |
| `technical-writing` | 把判据写成可执行、无歧义的表述 |

## 本仓库落点（当前三个欠账，见 `design-rationale.md` §四）

1. **五级枚举的推导**：`assumption / inference / single_source / multi_confirmed / official_verified` 为何恰好五级，只有使用、没有 derivation。
2. **`inference` 与 `single_source` 的判据边界**：两者只有枚举名，无可操作定义。
3. **短路与门的组合完备性**：无形式化模型证明「不存在绕过 G2 的路径」，需以 TLA+ 建模穷举（交给 M4）。

机制参考：`contracts.recompute_level()` 已实现 `independent_count = min(independent_count, source_count)`，多源确认门槛为 `source_count >= 2 且 independent_count >= 2`（见 `design-rationale.md` §二）。

## 完成判据

1. 每个枚举值有一句可判定定义，并附一个「属于」与一个「不属于」的样例。
2. 判据落在契约 schema、`themes/*/methods.yaml` 或 lint 中，而不是只写在文档里。
3. 边界样例进入回归，越界输入被机器拦下。
