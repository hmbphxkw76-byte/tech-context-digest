# Tech Life Research

经济 · 科技 · 教育 · 国际 · 政治 · 社会 研究报告仓库。报告由 agent 流水线生产；内容、数据与模板是仓库核心资产。

## 架构

- **`content/`**：六主题报告，维度顺序由 `engine/tools/layout.json` 声明（不得倒置）。
- **`engine/`**：能力库（`tools/` 渲染·抓取·归一化·台账·量化、`templates/`、`fact_cards/`、`vocabulary/`）与 agent 运行时（`agents/`）。
- **`data/`**：`raw/` 原始抓取、`processed/` 清洗后数据、`assets/` 图片图表。

## 用 agent 生产报告

```bash
export CREWAI_LLM_BASE_URL=<OpenAI 兼容端点>
export CREWAI_LLM_API_KEY=<key>
export CREWAI_LLM_MODEL=<model>

python -m engine.agents run --brief <任务简报路径>
```

固定流水线：`scope-resolver → collector → normalizer → verifier → analyst → writer → reviewer → publisher`。
产物落 `runtime/agent/<run_id>/`（幂等、字节确定性、失败留痕 append-only）。设计基线见 [engine/docs/agent-orchestration-design.md](engine/docs/agent-orchestration-design.md)。

## 验证

```bash
python -m engine.agents --selftest       # 契约 P1–P7
python -m engine.agents --store-test     # 存储幂等与确定性
python -m engine.agents --tools-test     # 工具层
python -m engine.agents.orchestrator    # 编排与回退语义
```

## 文档与协作

- 硬性约束：[AGENTS.md](AGENTS.md)
- Git 纪律：`task/<slug>-<session8>` 分支 + PR，不直推 `main`；提交网关 `python engine/tools/repo_sync.py`
- 依赖：[requirements.txt](requirements.txt)（含 crewai）；变更记录：[CHANGELOG.md](CHANGELOG.md)
