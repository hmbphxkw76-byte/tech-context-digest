# 中国经济宏观监测 · 月度提示词（prompt-monthly-monitor）

> **继承声明**：本提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [market-monitoring 类型模板](../../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) × [业务配置](./business-config.md)。冲突时以本提示词 ＞ 业务配置 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

## 一、输入

1. `./business-config.md`（单一事实源：变量、来源优先级、K/RL 阈值）
2. `data/processed/economy/china/monitoring/china_macro_metric_ledger.json`（指标台账与上期值）
3. 上一期 `reports/` 最近月度报告
4. 本期英文权威来源（登记于 `source_registry.json`）

## 二、输出结构（h2 固定）

1. 决策摘要（≤1 屏，仅结论，全部已核验 / 部分核验）
2. 关键数字卡（12–16 张，标注读数时点与信号灯）
3. 指标逐项对比（表格：编号 / 指标 / 上期 / 本期 / 方向 / 阈值距离 / 来源）
4. 三层信号合成（领先 / 同步 / 滞后）与信号灯判定
5. 专题与风险传导（触发时）
6. 场景切片（政策制定 / 投资决策）
7. 盲区与未核验项
8. 下期观察清单
9. 行动协议（五要素 + 三档优先级）
10. 台账更新编号与来源（含 delta 统计模块）

## 三、硬性规则

- 只使用英文来源；中文来源一律不采信、不登记、不引用。
- 关键数字须双源一致才可判「已核验」；单源标「部分核验」。
- 信息等级四级标注见信息分层规范；摘要只许已核验 + 部分核验。
- 自算数值标「假设乘积」并区间化；不得给出买卖价位 / 杠杆 / 仓位建议。
- 行动项必须含触发条件 / 阈值 / 责任角色 / 时限 / 验证指标。
- 生成中文正文 `reports/{YYYY-MM}_monthly.md` 与 `reports/en/{YYYY-MM}_monthly.md`。
