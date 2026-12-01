# 任务启动 · 周报周期清理与 Dubai 经济观察新线（trends 月度化）

- slug：`cycle-convergence-dubai-econ`
- 起点：`main`；分支：`task/cycle-convergence-dubai-econ-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/cycle-convergence-dubai-econ/`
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
- 一键闭环：`python engine/tools/local_mainline.py run --slug cycle-convergence-dubai-econ --title ...`

## 任务清单（6 项，详见 tasks.json）

- [pending] T-1 engine 层删除 weekly/trend-weekly 支持并同步规范
- [pending] T-2 trends 业务线月度化改造并删除周报产物
- [pending] T-3 生成 trends 2026-12 首期月报（中英双语）
- [pending] T-4 新建 economy/dubai/economy-observation 业务线（配置/提示词/台账）
- [pending] T-5 生成 Dubai 经济观察基线报告（中英双语）
- [pending] T-6 hub/INDEX 重建 + 词汇同步 + 门禁测试 + PR 提交

## 风险登记（2 项，详见 risks.json）

- R-1 weekly 清理波及共享规范与测试引发门禁失败（缓解：逐项跑 optimization_gate 与单测并修复）
- R-2 两份实质报告需英文权威来源（缓解：按 source-language-policy 采集并登记可核验 URL）

## 关联报告

- 无（手工/工具类任务）
