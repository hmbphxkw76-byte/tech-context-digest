# 任务启动 · tech/ai-security 三条月度业务线 2026-12 期报告（中英双语）

- slug：`monthly-2026-12-ai-security`
- 起点：`main`；分支：`task/monthly-2026-12-ai-security-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/monthly-2026-12-ai-security/`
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
- 一键闭环：`python engine/tools/local_mainline.py run --slug monthly-2026-12-ai-security --title ...`

## 任务清单（6 项，详见 tasks.json）

- [pending] T-1 读取三条线 business-config / 月度提示词 / 指标登记册与基线报告
- [pending] T-2 采集 2026-12 期英文权威来源并逐项核对追踪表
- [pending] T-3 生成三条线中文月度报告 reports/2026-12_monthly.html
- [pending] T-4 生成英文单语镜像 reports/en/2026-12_monthly.html
- [pending] T-5 回写指标登记册与 source_registry
- [pending] T-6 统一门禁零 [E] 并 repo_sync --gate 提交、开 PR

## 风险登记（3 项，详见 risks.json）

- R-1 2026-12 期宏观数据多截至 11 月（缓解：在报告头标注本期读数时点，不编造 12 月数据）
- R-2 github/英文源访问间歇失败或某项无新发布（缓解：按核验轻运行处理并注明截至日期无更新，不虚构变化）
- R-3 英文镜像与源文件结构/样式漂移（缓解：以 page_build_check + consistency + regen_drift 校验并逐字节保留 style）

## 关联报告

- `content/tech/ai-security/competitive-intelligence/dubai/reports/2026-12_monthly.html`
- `content/tech/ai-security/dubai/reports/2026-12_monthly.html`
- `content/tech/ai-security/industry-research/dubai/reports/2026-12_monthly.html`
