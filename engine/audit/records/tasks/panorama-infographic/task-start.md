# 任务启动 · 新增全景信息图型（panorama）报告类型并落地「操作系统与基础软件」首期业务线

- slug：`panorama-infographic`
- 起点：`main`；分支：`task/panorama-infographic-<session8>`（见 `branch_registry.json`）
- 计划工件目录：`engine/audit/records/` 下的 `tasks/panorama-infographic/`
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
- 一键闭环：`python engine/tools/local_mainline.py run --slug panorama-infographic --title ...`

## 任务清单（8 项，详见 tasks.json）

- [pending] T-1 规范注册：template-registry 新增 panorama 类型与模板目录
- [pending] T-2 compliance-rules.json 登记 panorama 骨架（baseline 期）
- [pending] T-3 PAGE-BUILD-SPEC/governance 增补 panorama 页面类型与深色令牌体系
- [pending] T-4 page_build_check 增加 panorama 分支；report_style 增加深色令牌集
- [pending] T-5 layout.json 登记 tech 新分类并建业务线 content/tech/foundational-software
- [pending] T-6 数据层：英文一手来源登记 + 世界地图 SVG 资产 + 指标台账
- [pending] T-7 生成器 build_panorama.py 与首期成稿「操作系统与基础软件」
- [pending] T-8 验证：optimization_gate --probe 全绿、hub 重建、测试通过

## 风险登记（3 项，详见 risks.json）

- R-1 深色令牌与既有 canonical 门禁冲突（缓解：以独立页面类型分支隔离，不改既有报告校验）
- R-2 首期数值一手核验不足（缓解：全部数值带 verify_status 分级，未核验显式标注待核实）
- R-3 世界地图资产版权与体积（缓解：采用公开地理数据精简 SVG，标注来源，控制预算）

## 关联报告

- 无（手工/工具类任务）
