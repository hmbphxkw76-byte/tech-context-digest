# blueprint-parity ｜ 蓝图表格声明 ↔ 代码常量

## 用户视角

`rebuild-blueprint.md` 自我声明为**唯一事实源**，但此前没有任何 Python 读取或比对它——
漂移只能靠周期性人工评审发现（实证：新投产的 `real-estate-investment` 类型由评审回写蓝图）。

## 现在：可机读断言进门禁

```bash
python -m engine.verification.blueprint_parity   # 自检（含模板缺失/版本漂移反例）
python -m engine verify                          # 门禁项 blueprint_parity
```

| 断言 | 来源 | 比对对象 |
|---|---|---|
| §5.3 类型表列出的类型 | 蓝图表格 | `engine/templates/<type>.md` 存在 |
| §7 阶段门 G1–G5 | 蓝图表格 | `engine.tools.gates` 同名判定函数存在 |
| 版本一致 | 主标题 + 增补注记 | `contracts.SCHEMA_VERSION` == 主版本 == 注记最大值 |
| 等级词表 | §6/§8 正文出现词 | ⊆ `contracts.LEVELS` |

解析失败即 FAIL（蓝图为入库资产，缺失/不可解析本身就是缺陷），**不 SKIP**。

## 首次实跑即收口一处漂移

`SCHEMA_VERSION=3.2` 与蓝图主标题 `v3.2`、§6.3 注记 `v3.3`、§21 注记 `v3.4` 长期不同源。
现已统一为 **v3.4**，并在蓝图头部补齐 v3.3/v3.4 增补注记行，由本模块持续对账。

## 边界（如实登记）

- 只解析**结构明确、格式稳定**的表格/标题，不做散文意图理解（那仍是人工评审的领地）；
- markdown 表格若改写格式，门禁会 FAIL 而非误判——这是有意的保守取向；
- 版本注记采用括号内 `vX.Y` 匹配，新增其它书写形式需同步本模块。
