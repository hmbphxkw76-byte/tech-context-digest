# 任务启动 · Dubai 经济观察缺口补采（K03/K06–K09）

- slug：`dubai-gap-backfill`
- 起点：`main`；分支：`task/dubai-gap-backfill-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/dubai-gap-backfill/`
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
- 一键闭环：`python engine/tools/local_mainline.py run --slug dubai-gap-backfill --title ...`

## 任务清单（4 项，详见 tasks.json）

- [pending] T-1 台账与来源登记回填 K03/K06/K07/K08/K09
- [pending] T-2 基线报告中英更新（分组读数/信号矩阵/缺口清单/数字卡）
- [pending] T-3 business-config 口径与来源分级同步
- [pending] T-4 重生成 HTML、跑门禁、提交并合并

## 风险登记（1 项，详见 risks.json）

- R-1 K09 降级联邦口径需显式标注防误读（缓解：正文与台账双处注明「联邦≠迪拜」）

## 关联报告

- 无（手工/工具类任务）
