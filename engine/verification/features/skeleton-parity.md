# skeleton-parity ｜ 报告骨架与主题注册表逐字一致

## 用户视角

蓝图 §5.3/§6.1 要求「C6.sections 的节序与必选节须与 `themes/<theme>/report_structures.yaml`
逐字一致」，但注册表此前**零 Python 消费者**——漂移只能靠人工评审发现（实证：
`governance-review-2027-01-01-bi-zhi-2.md` 抓到「値不值」与日式汉字混入）。

## 现在：注册表是机器输入

```bash
python -m engine.tools.skeleton      # 自检：正例/错字/删节/乱序/hint 未命中/解析拒绝/缺表
python -m engine verify              # 门禁项 skeleton；G4 阶段门内建比对
```

- `load_structure(theme)` 解析主题注册表（**零依赖 YAML 子集**：项目声明引擎仅用标准库，
  故不引入 PyYAML；遇到 block scalar 等不支持结构直接抛错，不静默解析错）。
- `resolve_variants(structure, hint)` 按 run 标识收敛变体；未命中时退化为「与任一变体内
  逐字一致即通过」，并标注歧义——**宁可放宽归属，不放任何字面漂移**。
- `problems(titles, structure, hint)` 逐字比对节序；接入 `gates.run_pipeline_gates` 的 G4、
  `runner._gate_problems("G4")`（生产）与 `verify.check_run_products`（复验）。

## 首次实跑即命中真实缺陷

本地 run（升学方向选择主题）C6 为 11 节，而注册表该变体曾声明 12 节（含副标题、日式汉字）。
本轮按「注册表是唯一声明、承认既成形态」对齐注册表，并把措辞规范化登记为接受边界
（台账 `themes:japan:gradschool-selection-wording`，需重跑该主题 run 与全量复验后统一）。

## 边界（如实登记）

- 只覆盖**本地产物（run 期）**；runtime 不入库，历史 46 份内容层发布物无法回溯校验。
- 比对粒度为**节标题序列**，不校验节内句子组织（那属类型模板与人工清单）。
- 变体归属在 hint 未命中时为「任一变体」，可能放过"挂错变体但字面恰好一致"的罕见情形。
