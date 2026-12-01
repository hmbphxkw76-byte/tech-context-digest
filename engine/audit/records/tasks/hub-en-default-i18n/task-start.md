# 任务启动 · 首页英文视图全量英文化并默认英文显示

- slug：`hub-en-default-i18n`
- 起点：`main`；分支：`task/hub-en-default-i18n-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/hub-en-default-i18n/`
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
- 一键闭环：`python engine/tools/local_mainline.py run --slug hub-en-default-i18n --title ...`

## 任务清单（5 项，详见 tasks.json）

- [pending] T-1 落库主题/类别/类型/业务线英文名（layout.json、template-registry、{{TOPIC_EN}}）
- [pending] T-2 build_hub 默认英文、去 Language 标签、index+reader 双语 UI
- [pending] T-3 重新生成 index/reader 并通过统一门禁
- [pending] T-4 修复搜索索引路径大小写失真导致的链接校验断链
- [pending] T-5 共享事实域用例改用各业务线最新报告期锚点（去除墙钟漂移）

## 风险登记（1 项，详见 risks.json）

- R-1 英文文案与中文语义漂移（缓解：PR 审阅并由 build_hub 单一事实源生成）

## 关联报告

- 无（手工/工具类任务）
