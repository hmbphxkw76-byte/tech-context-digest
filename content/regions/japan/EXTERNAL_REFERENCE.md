# 外部参考区标记（EXTERNAL_REFERENCE.md）

本目录（`content/regions/japan/`）是**历史导入的参考素材区**，不是本平台流水线的自产产出：

- 内容来源：历史导入的月度报告集（21 主题 × 两期），一次性冻结；本仓库不依赖任何外部 repo 运行。后续如需更新，由维护者按 `data/raw/japan/archive/<主题slug>/reports/*.{md,html}` 布局放入归档，经 `engine/tools/sync_japan_reports.py` 搬运并去交叉引用。
- 本目录不含 `state.json`、C0–C8 契约链或运行回执，不参与台账哈希对账。
- `engine/verify.py` 依据本标记文件将其排除在「已发布产物」口径之外。

矩阵设计见 engine/docs/region-industry-matrix.md（区域 × 行业交叉矩阵设计，定稿 v0.3）。
