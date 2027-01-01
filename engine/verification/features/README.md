# 功能地图（verify-tech-context-digest）

| 特性 | 用户视角 | 驱动 mode |
|---|---|---|
| [aggregate-gate](aggregate-gate.md) | 改了代码，底座还成立吗 | `doctor` / `python -m engine verify` |
| [e2e-release](e2e-release.md) | 这次 run 真的走通到发布了吗 | `happy` |
| [g2-hard-block](g2-hard-block.md) | 假证据能不能混进分析、跨来源平级冲突能否稳定裁决 | `block` |
| [incremental-resume](incremental-resume.md) | 中断了怎么续跑、改了产物会怎样 | `resume` / `tamper` / `lineage` / `crash` |
| [multi-theme](multi-theme.md) | 新主题接入底座要做什么、怎么验 | `theme <theme> [scope]` |
| [content-render-parity](content-render-parity.md) | 发布后产物被手改，门禁还拦得住吗 | `doctor` / `python -m engine verify` |
| [html-first-charts](html-first-charts.md) | 报告只发 HTML 且图表丰富，数字防虚构怎么保证 | `doctor` / `python -m engine verify` |
| [evidence-audit](evidence-audit.md) | 声明里的数字/日期在快照里找不到依据，能不能发布 | `doctor` / `python -m engine verify`（G2 内建拦截） |
| [source-links](source-links.md) | 发布后的 HTML 被手改成裸角标/伪链接/删文献块，门禁还拦得住吗 | `doctor` / `python -m engine verify` |
| [gap-driven-retrieval](gap-driven-retrieval.md) | 证据缺口怎么变成受控补证工单、获批后才可以佐证 | `gap` / `python -m engine verify`（G2 内建校验） |
| [governance-convergence](governance-convergence.md) | 必治会不会卡住反复修／越修越多，永远关不了会话 | `doctor` / `python -m engine verify`（governance / gov_model / gov_formal / gov_ledger） |
| [skeleton-parity](skeleton-parity.md) | 报告节序/必选节与主题注册表不一致，能不能在过门时拦住 | `doctor` / `python -m engine verify`（skeleton / gates） |
| [blueprint-parity](blueprint-parity.md) | 蓝图表格声明与代码常量漂移，机器能不能发现 | `doctor` / `python -m engine verify`（blueprint_parity） |
| [decision-lineage](decision-lineage.md) | 本期结论是维持、修正还是推翻上期判断，决策件能不能声明并被校验 | `python -m engine.tools.contracts` / `python -m engine verify`（G4 内建） |

新增特性时先在此表登记，再写特性文件，最后改 `scripts/drive_e2e.py`——顺序不可颠倒。
