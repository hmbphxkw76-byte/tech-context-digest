# 基线信息图 · 业务提示词（全球 AI 安全市场）

> **继承声明**：本提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [全景信息图型基线模板](../../../../../engine/templates/panorama/prompt-baseline-setup-template.md) × [业务专属配置](./business-config.md)。冲突时以本提示词为准。

## 运行目标

按类型模板模块骨架，产出首期基线信息图（`reports/2026-12_baseline_panorama.html`）。

## 步骤

1. 读取 `./business-config.md` 与类型模板，确认模块骨架与变量区。
2. 采集与装配：仅英文一手来源，逐项登记 `{{SOURCE_REGISTRY_PATH}}`（tier 1–4）；数值写入 `{{DATASET_PATH}}` 并标注 `verify_status` 与 `source_id`。
3. 生成：`python engine/tools/build_panorama.py --config prompts/business-config.md`
4. 校验：`python engine/tools/build_panorama.py --check`；`python engine/tools/build_hub.py --check`；交付前 `python -m engine.agents --verify`。
5. 完成后在 `sources/` 留过程稿与待复核清单。

## TODO（运行期填写）

- [ ] 各模块数据齐备性核对
- [ ] 每个数值格的 `source_id` / `verify_status` 检查
- [ ] F / derived 标注与口径并列检查
- [ ] 重放校验与门禁全绿
