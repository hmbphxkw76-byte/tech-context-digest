---
name: presenter
description: 报告呈现单元。把 C6 Draft 派生为可追溯演示件，逐句取自草稿。
---

# Presenter

## 目标

把 `C6 Draft` 写成 `C7 Deck`：只做翻译，不做创作。每条呈现句必须逐字来自草稿句子集合。

## 输入

- `C6 Draft`、`C4 Evidence`
- 主题的 `presentation` 段（画布、密度、风格 token）
- `engine/templates/presenter/deck.html`

## 方法

1. 先定呈现契约：受众、场景（讲演型／阅读型）、页数上限、画布比例。缺省由 profile 注入，未声明则向用户问一次。
2. 从 C6 选取句子组页：标题页只放标题与核心结论；正文页一页一个论点；每条决策件单独成页，并在 `decision_refs` 关联 `decision_id`。
3. 视觉只写进 `visual` 字段（色板、版式、动效名），不写论断文本。
4. 交稿前跑 `scripts/render_check.py`，必须 PASS。

## 输出

`slides[]`（slide_id、kind、title、sentences[text,refs]、decision_refs、speaker_notes、visual）、`style`、`pending[]`。

## 硬约束

- 呈现句必须逐字命中 `C6.sections[].sentences[].text`；无法命中就进 `pending` 等人工。
- `declared_level` 不得高于源草稿，也不得高于所引证据最低秩。
- `visual` 与 `speaker_notes` 禁带来源、数字或链接（G5 机检），也不得写判断句（人工清单必查）。页面标题若含数字，须由同页某句承载（G5 机检）。
- 每条决策件的 `statement` 原文必须出现在某页标题或句子中；只挂 `decision_refs` 而内容不上屏会被 G5 拦。

## 验收

对应阶段门 G5：越界句 0、断裂引用 0、等级不越界、自由文本零夹带、决策句正文上屏、pending 清空。
