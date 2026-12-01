# 任务启动 · 2026-12 月度报告 · 第三批（economy/china/monitoring、economy/dubai/apartment、education/study-abroad、international/immigration 两条）

- slug：`monthly-2026-12-batch3`
- 起点：`main`；分支：`task/monthly-2026-12-batch3-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/monthly-2026-12-batch3/`
  - `plan.json`（计划与 N0–N8 映射）
  - `tasks.json`（任务分解）
  - `risks.json`（风险登记）
  - `task-start.md`（本文件）

## 体系映射（主体保留，增量吸收）

| 节点 | 名称 | 说明 |
|---|---|---|
| N0 | 需求与配置 | business-config / layout.json 维度注册 |
| N0.5 | 任务计划（mainline 阶段 2 吸收） | plan.json / tasks.json / risks.json / task-start.md |
| N1 | 信息采集 | source_registry / 台账 / 发布日历 |
| N2 | 信息筛选与分级 | 四层分级 + 双源 + 死链 |
| N3 | 信息分类 | 类型 / 维度 / 归位 |
| N4 | 内容生成 | 四层提示词继承 + 量化模型 |
| N5 | 渲染与交付 | canonical 样式 + 自包含 HTML |
| N6 | 质量校验与审计 | 统一门禁 + 审计四环节 |
| N7 | 发布 / 索引 / 归档 | hub / INDEX / 指纹 / 归档 |
| N8 | 运维与监控 | CI 工作流 + 告警 |

## 复用入口（不得另写一套校验）

- 统一门禁：`python engine/tools/optimization_gate.py --gate-period auto --source-gate-period auto --probe`
- 提交网关：`python engine/tools/repo_sync.py run --message ... --paths ... --gate`
- 端到端编排：`python engine/tools/pipeline_runner.py validate`
- 一键闭环：`python engine/tools/local_mainline.py run --slug monthly-2026-12-batch3 --title ...`

## 任务清单（6 项，详见 tasks.json）

- [completed] T-1 读取五条线 business-config / 月度提示词 / 指标登记册与来源登记
- [completed] T-2 采集 2026-12 期英文权威来源并回写 source_registry
- [completed] T-3 生成五条线中文月报（HTML，v2.1，读数时点 2026-12-01）
- [completed] T-4 生成五条线英文镜像 reports/en/
- [completed] T-5 回写各线指标登记册活值
- [completed] T-6 统一门禁 + 页面校验 + 发布指纹清零并提交开 PR

## 完成记录（2026-12-01）

- 五条线 2026-12 月中英产物齐备：china/monitoring、dubai/apartment、study-abroad、immigration、immigration/dubai。
- 统一门禁 `optimization_gate.py --gate-period auto --source-gate-period auto --probe`：0 [E] / 8 警告（不阻断）；consistency 0 警告；lint 0 错误。
- hub 已重建（index.html / reader.html，6 主题 19 业务线），发布指纹已重新 emit（68 份，重复内容 0 组）。
- 经 `repo_sync.py run --gate` 提交至 `task/monthly-2026-12-batch3-<session8>` 并开 PR。

## 风险登记（2 项，详见 risks.json）

- R-1 github.com（缓解：443 间歇性重置导致推送失败）
- R-2 分支与 main 分叉导致变基冲突（index/branch_registry）（缓解：人工合并后重建 hub）

## 关联报告

- `content/economy/china/monitoring/reports/2026-12_monthly.html`
- `content/economy/dubai/apartment/reports/2026-12_monthly.html`
- `content/education/study-abroad/reports/2026-12_monthly.html`
- `content/international/immigration/dubai/reports/2026-12_monthly.html`
- `content/international/immigration/reports/2026-12_monthly.html`
