# M4　不变量穷举（形式化补全）

> **一句话**：把不变量写成谓词，用穷举／随机输入跑一遍，把失败路径转成回归用例，并定期复核模型是否仍贴合代码。

## 链条

抽取不变量 → 写成形式化模型或可执行谓词 → 穷举／随机遍历 → 失败路径最小化 → 转回归用例 → 代码变更后复核模型

## 为什么有效

门禁清单是人写的，人写的清单会漏。形式化模型把「不存在绕过路径」从信念变成可穷举的命题，是唯一能证明**完备性**的手段。

## 技能组合

| 技能 | 角色 |
|---|---|
| `statechart` | TLC／Lean 建模与检查，输出最短 bug 路径或引理图 |
| `create-formal-verification-skill` | 为漏洞成本最高、测试覆盖最弱的代码生成项目级验证技能 |
| `maintain-formal-verification-skill` | 代码变更后同步模型，判断偏差是模型漂移还是代码 bug |
| `principle-prove-it-works` | 交付前对真实工件验证，不拿代理指标代替 |

## 本仓库落点

- `engine/docs/Pipeline.tla`：可读的形式化规格；文件头注明「不变量的可执行穷举见 `engine/scheduler/model_check.py`」。
- `engine/scheduler/model_check.py`：不变量穷举的可执行入口。
- `runtime/_tla/tla2tools.jar`：本地 TLC 工具链（`runtime/` 不入库）。
- `.github/workflows/ci.yml:33-34`：TLC 复核目前列为**可选**，注释说明工具链不随仓库分发。

## 完成判据

1. 每条不变量都有对应谓词，且在 `model_check.py` 或 TLC 中可执行。
2. 至少一次穷举跑出全绿，或把发现的失败路径转成回归用例。
3. 代码变更触及被验证逻辑时，先跑 `maintain-formal-verification-skill` 复核模型，再谈实现。
4. 中期目标：把 TLC 复核接成 CI job（需自备工具链），让「形式化背书」从可选变为兜底。
