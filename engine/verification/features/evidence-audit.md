# 证据强度审计（evidence-audit）

## 用户视角

「声明里的数字在快照里找不到依据，报告还能发吗？」——不能。对抗审查不再靠人工通读，而是由门禁直接判。

## 机制

- `engine/tools/evidence_audit.py`：把每条 claim 的 `statement` 与 `level_basis.anchor`／快照正文比对，输出分类：
  - `W6换算`：数字/日期换算了记数法（和历↔西历、万/億分组、英文月份），快照内可找回原值；要求显式括注。
  - `W7无据` / `W5日期无据`：快照内任何写法都找不到——**硬失败**。
  - 软项计数：`W2锚点过短`、`W3单源官方`、`W4非官方类型`（登记口径而非越界）。
- `engine/tools/gates.py::g2_evidence` 内建同一套检查：run 在 verify 阶段即被拦，未过 G2 就进不到分析与发布。
- `engine/verify.py::check_evidence_audit`：全仓复跑，`W7/W5` 任一非零即 FAIL，其余计数上屏。
- 产物：`data/processed/evidence_audit.tsv`（按 run 排序的问题清单）＋同名 `.json`。

## 怎么驱动

```bash
python -m engine.tools.gates                 # 门自检（含无据数字正/负用例）
python -m engine.tools.evidence_audit --tsv data/processed/evidence_audit.tsv
python -m engine verify                      # evidence_audit 行：真无据必须为 0
```

## 坑

- 中文写西历（2027-04-01）而快照是令和记年，属于 `W6换算`，不是错误；但必须写成「令和 9 年 4 月 1 日（2027-04-01）」，否则工具无法回溯。
- 括注换算由 `_strip_annot` 识别后剔除，不会误报；英文月份（July 26, 2024）需原样引用或加括注，纯数字日期会判 `W7`。
- 改 C4 会刷新 C8 回执指纹；历史 run 修证据后须重跑 orchestrate，否则 `run_products` 报指纹不一致。
