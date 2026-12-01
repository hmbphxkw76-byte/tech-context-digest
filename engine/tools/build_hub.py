"""汇总页生成（CI: ci.yml --check 校验 / html-sync、scheduled-maintenance 重新生成）。

生成 index.html（报告枢纽：居中标题取 _common.SITE_BRAND + 主题 / 业务线 / 报告 /
报告类型四项统计，下方为筛选栏与报告列表）与 reader.html（在线阅读器：navy 渐变
头部 + sticky 筛选栏 + 侧栏报告列表 + iframe 阅读区，?report=<路径> 直达）。

筛选栏「主题」chips 为**一级主题**（经济 / 科技 / 教育 / 国际 / 政治 / 社会）；
正文按一级主题分组，声明了 subcategory 维度的主题（tech）再按 category
（AI安全 / AI应用）分组。主题与报告全部由文件系统自动发现（iter_business_dirs +
reports/*.html）；主题元数据（主题 / 分组 / 业务线名 / 报告类型）取自各业务线
prompts/business-config.md 与 layout.json（category_names），类型名称解析自
engine/templates/template-registry.md 第二节。新增业务线或报告后重新生成即可，
统计与列表自动更新，无需改动本文件。

视觉设计沿用仓库 canonical 设计令牌（与 content/economy/dubai/apartment 报告及 md2html 对齐）：
navy 渐变 Hero、sticky 筛选栏、chips 标签栏、卡片网格、页脚与回顶按钮。
reader.html 直接复用 index.html 的设计令牌与公共组件（筛选栏 / chips / 卡片 /
页脚 / 回顶），在其上追加阅读器专属布局（头部 / 侧栏 / iframe / 移动端抽屉），
响应式断点与主页一致（960px / 560px）。

消费端反馈入口（T-06）：两页页脚统一输出「反馈 / 纠错」静态链接
（report_style.feedback_link，data-feedback 占位，不引入外部服务；消费侧指标 probe 未接线）。

--check 模式（ci.yml 使用）：重新计算内容与现有文件比对；
- 文件存在且一致 -> 退出码 0
- 文件存在但过期 -> 退出码 1（阻断合并）
- 文件不存在    -> 退出码 0 并提示（全新克隆尚未生成，由定时维护首建）

退出码（生成模式）：0 = 成功；1 = 写入失败。
"""
from __future__ import annotations

import argparse
import html as html_mod
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _common import (  # noqa: E402
    CYCLE_ORDER,
    CYCLE_WINDOWS,
    HIGHLIGHT_CYCLES,
    ROOT,
    SITE_BRAND,
    TEMPLATE_DIR,
    iter_business_dirs,
    iter_business_reports,
    load_layout,
    period_months,
    prev_period,
    report_title,
)
from report_style import FEEDBACK_ATTR, FEEDBACK_URL  # noqa: E402

CYCLE_LABEL = {"monthly": "月度", "quarterly": "季度", "annual": "年度", "baseline": "基线", "weekly": "周报"}
CYCLE_LABEL_EN = {"monthly": "Monthly", "quarterly": "Quarterly", "annual": "Annual", "baseline": "Baseline", "weekly": "Weekly"}

# 类型标签简称（用于筛选栏 chips；完整名称见 template-registry.md，hover title 展示全称）
TYPE_SHORT = {
    "market-monitoring": "市场动态",
    "trend-weekly": "行业趋势",
    "employment-research": "职业就业",
    "competitive-intelligence": "竞争情报",
    "sentiment-monitoring": "舆情监测",
    "consumer-research": "用户调研",
    "industry-research": "行业研究",
    "market-sizing": "市场规模",
    "investment-research": "投资分析",
    "policy-analysis": "政策法规",
    "feasibility-study": "市场进入",
    "flash-commentary": "快评点评",
    "whitepaper": "白皮书",
    "decision-dashboard": "决策仪表盘",
}

# 类型标签英文简称（与 TYPE_SHORT 同键；用于筛选栏 chips 英文视图）
TYPE_SHORT_EN = {
    "market-monitoring": "Market Dynamics",
    "trend-weekly": "Industry Trends",
    "employment-research": "Employment",
    "competitive-intelligence": "Competitive Intel.",
    "sentiment-monitoring": "Sentiment",
    "consumer-research": "Consumer Research",
    "industry-research": "Industry Research",
    "market-sizing": "Market Sizing",
    "investment-research": "Investment Analysis",
    "policy-analysis": "Policy & Regulation",
    "feasibility-study": "Market Entry",
    "flash-commentary": "Flash Commentary",
    "whitepaper": "Whitepaper",
    "decision-dashboard": "Decision Dashboard",
}

# 类型模板引用正则（与 compliance_check.TYPE_REF_RE 保持一致）
TYPE_REF_RE = re.compile(r"engine/templates/([a-z0-9]+(?:-[a-z0-9]+)*)/")
# template-registry.md 第二节类型清单行：| 类型 ID | 类型名称 | ...
TYPE_ROW_RE = re.compile(r"^\|\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*\|\s*([^|]+?)\s*\|", re.MULTILINE)
# 英文名称列（第 3 列）：| 类型 ID | 类型名称 | 英文名称 | ...
TYPE_ROW_EN_RE = re.compile(r"^\|\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*\|\s*[^|]+\|\s*([^|]+?)\s*\|", re.MULTILINE)
TYPE_SECTION_RE = re.compile(r"##\s*二、已注册类型清单(.*?)(?:\n##\s|\Z)", re.DOTALL)

# 设计令牌与组件样式（canonical，与 content/economy/dubai/apartment 报告 / md2html 对齐）
_STYLE = """\
:root{
  --radius-sm:8px; --radius:12px; --radius-lg:16px; --radius-pill:999px;
  --shadow:0 1px 3px rgba(20,40,70,.06); --shadow-md:0 4px 14px rgba(20,40,70,.09);
  --shadow-lg:0 10px 30px rgba(15,35,56,.2);
  --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px; --space-5:24px; --space-6:32px;
  --font-sans:"Microsoft YaHei","PingFang SC","Segoe UI",Arial,sans-serif;
  --font-mono:"SFMono-Regular",Consolas,"Liberation Mono",monospace;
  --focus-ring:0 0 0 3px rgba(63,111,176,.35);
  --transition:.15s ease;
  --bg:#f4f6f9; --card:#ffffff; --ink:#15202b; --ink2:#465667; --ink3:#657180;
  --line:#e1e7ee; --line2:#eef2f6;
  --navy:#16324f; --navy2:#2f5597; --blue:#3f6fb0; --blue-l:#eaf1fa;
  --red:#a83224; --red-d:#822116; --red-l:#fbece8;
  --pre:#b8541c; --pre-l:#fdf1e4;
  --green:#1c7444; --green-l:#eaf5ef;
  --amber:#956612; --amber-l:#fdf4e2;
  --gray:#646f7b; --gray-l:#eff2f4;
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{font-family:var(--font-sans);background:var(--bg);color:var(--ink);line-height:1.76;font-size:14.5px}
a{color:var(--navy2);text-decoration:none}
a:hover{text-decoration:underline}

/* ── Hero：居中标题 + 四项统计 ── */
.hero{background:linear-gradient(128deg,#0f2338 0%,#16324f 52%,#2f5597 100%);
  color:#fff;padding:14px 40px 18px;text-align:center}
.hero .stats{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;margin-top:0}
.hero .stat{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);
  border-radius:var(--radius);padding:14px 26px;min-width:128px;
  font-size:13px;color:rgba(255,255,255,.85)}
.hero .stat b{display:block;font-size:26px;font-weight:700;color:#fff;
  letter-spacing:.5px;line-height:1.3}

/* ── 筛选栏 ── */
.filterbar{position:sticky;top:0;z-index:40;
  background:rgba(244,246,249,.95);backdrop-filter:blur(6px);
  border-bottom:1px solid var(--line);padding:12px 24px;
  display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.filterbar>input{flex:1;min-width:200px;max-width:360px;padding:8px 14px;
  border:1px solid var(--line);border-radius:18px;font-size:13.5px;background:#fff;
  outline:none;font-family:inherit;color:var(--ink)}
.filterbar>input:focus{border-color:var(--blue);box-shadow:var(--focus-ring)}
.chips{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.chips .chips-label{font-size:12px;color:var(--ink3);margin-right:2px;white-space:nowrap}
.chip{border:1px solid var(--line);background:#fff;border-radius:14px;padding:4px 12px;
  font-size:12.5px;color:var(--ink2);cursor:pointer;user-select:none;font-family:inherit;
  transition:background var(--transition),border-color var(--transition),color var(--transition)}
.chip:hover{border-color:var(--blue)}
.chip.on{background:var(--navy);border-color:var(--navy);color:#fff}
.chips-type{flex-basis:100%;flex-wrap:wrap;gap:5px;min-width:0}
.chips-type .chip{font-size:12px;padding:3px 10px;flex:1 1 auto;min-width:0;
  text-align:center;white-space:nowrap;overflow:hidden}
.filterbar .count{font-size:12px;color:var(--ink3);margin-left:auto;white-space:nowrap}

/* ── 主区：主题 → 分组 → 业务线 → 报告 ── */
.main{max-width:1240px;margin:0 auto;padding:8px 24px 50px}
.theme{margin-bottom:12px}
.theme-head{display:flex;align-items:baseline;gap:10px;margin:26px 0 4px}
.theme-head h2{font-size:20px;color:var(--navy)}
.theme-head .rcount{font-size:11.5px;color:var(--ink3)}
.group{margin:0 0 4px}
.group-head{margin:14px 0 2px}
.group-head h3{font-size:14.5px;color:var(--navy2);letter-spacing:.3px}
.topic{margin:18px 0 6px;scroll-margin-top:64px}
.topic-head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;
  border-left:4px solid var(--navy2);padding:2px 0 2px 12px;margin:0 0 12px}
.topic-head h3{font-size:17px;color:var(--navy)}
.topic-head .badge{font-size:11px;border-radius:3px;padding:1px 7px;background:var(--blue-l);
  color:var(--navy2);white-space:nowrap;font-weight:600}
.topic-head .count{font-size:11.5px;color:var(--ink3);margin-left:auto;white-space:nowrap}
.reports{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));
  gap:14px;margin:0 0 6px}
.rcard{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:14px 16px;display:flex;flex-direction:column;gap:6px;box-shadow:var(--shadow);
  transition:border-color var(--transition),box-shadow var(--transition)}
.rcard:hover{border-color:#c9d6e6;box-shadow:var(--shadow-md)}
.rcard .row1{display:flex;align-items:center;gap:8px}
.tag{display:inline-block;font-size:11px;padding:1px 7px;border-radius:10px;
  background:#eef3f8;color:var(--navy);border:1px solid var(--line);white-space:nowrap}
.rcard .period{font-size:12px;color:var(--ink3);font-variant-numeric:tabular-nums}
.rcard h4{font-size:14.5px;color:var(--navy);line-height:1.5}
.rcard h4 a{color:var(--navy)}
.rcard .path{font-size:11px;color:var(--ink3);font-family:var(--font-mono);
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.noresult{padding:44px 20px;text-align:center;color:var(--ink3);font-size:13.5px;
  grid-column:1/-1}

/* ── 周期分组 / 本期更新 / 更多 ── */
.cycle{margin:0 0 10px}
.cycle-head{display:flex;align-items:baseline;gap:8px;margin:0 0 8px}
.cycle-name{font-size:12.5px;font-weight:600;color:var(--ink2);letter-spacing:.3px}
.cycle-flag{font-size:11px;color:var(--green);background:var(--green-l);
  border:1px solid #cfe6d8;border-radius:10px;padding:1px 7px;white-space:nowrap}
.tag-updated{background:var(--green-l);color:var(--green);border-color:#cfe6d8;font-weight:600}
.tag-type{background:var(--blue-l);color:var(--navy2);border-color:#d6e3f2}
.more{margin:2px 0 6px}
.more>summary{cursor:pointer;font-size:12.5px;color:var(--navy2);list-style:none;
  padding:6px 10px;border:1px dashed var(--line);border-radius:var(--radius-sm);user-select:none}
.more>summary::-webkit-details-marker{display:none}
.more>summary:hover{border-color:var(--blue);color:var(--navy)}
.more>summary:focus-visible{outline:2px solid var(--blue);outline-offset:1px}
.more[open]>summary{margin-bottom:8px;border-style:solid}
.base-note{font-size:12px;color:var(--ink3);white-space:nowrap}

/* ── 页脚 / 回到顶部 ── */
.footer{text-align:center;color:var(--ink3);font-size:11.5px;padding:26px 20px 36px;
  line-height:1.9;border-top:1px solid var(--line)}
.feedback-link{color:var(--navy2);text-decoration:none;border-bottom:1px dotted #9db9da;font-weight:600}
.feedback-link:hover{color:var(--navy);border-bottom:1px solid var(--blue)}
.totop{position:fixed;right:22px;bottom:22px;width:40px;height:40px;border-radius:50%;
  background:var(--navy);color:#fff;border:0;font-size:17px;cursor:pointer;
  box-shadow:0 4px 14px rgba(15,35,56,.3);opacity:0;pointer-events:none;
  transition:opacity var(--transition);z-index:70;font-family:inherit}
.totop.show{opacity:1;pointer-events:auto}

/* ── 跳转链接 / 打印 ── */
.skip-link{position:absolute;left:12px;top:-48px;z-index:100;background:var(--navy);color:#fff;
  padding:8px 16px;border-radius:0 0 8px 8px;font-size:12.5px;transition:top var(--transition)}
.skip-link:focus{top:0;color:#fff;text-decoration:none}
@media print{
  .filterbar,.totop,.skip-link{display:none}
  body{background:#fff}
  .main{padding:0}
}

/* ── 响应式 ── */
@media (max-width:960px){
  .filterbar{padding:10px 14px}
  .filterbar>input{max-width:none}
  .hero{padding:26px 22px 28px}
  .hero h1{font-size:36px}
  .main{padding:6px 14px 40px}
  .reports{grid-template-columns:1fr}
  .totop{right:14px;bottom:14px}
}
@media (max-width:560px){
  .hero{padding:16px 14px 18px}
  .hero .stats{gap:10px}
  .hero .stat{min-width:calc(50% - 5px);padding:12px 14px}
  .hot-strip{flex-direction:column;align-items:flex-start;gap:6px}
  .topic-head h3{font-size:15.5px}
  .filterbar .count{margin-left:0;width:100%}
}

/* ── 统计行下方：热点事件跑马灯（左→右循环，hub → hot-news-monitor）── */
.hot-marquee{margin-top:12px}
.hm-view{overflow:hidden;width:100%}
.hm-track{display:flex;gap:10px;width:max-content;
  animation:hm-scroll var(--hm-dur,36s) linear infinite}
.hot-marquee:hover .hm-track{animation-play-state:paused}
.hot-card{flex:0 0 auto;width:220px;background:rgba(255,255,255,.08);
  border:1px solid rgba(255,255,255,.18);color:#fff;border-radius:9px;
  padding:8px 12px;text-decoration:none;box-sizing:border-box}
.hot-card:hover{background:rgba(255,255,255,.16);text-decoration:none}
.hot-card b{display:block;font-size:12.5px;line-height:1.35;white-space:nowrap;
  overflow:hidden;text-overflow:ellipsis}
.hot-card span{font-size:11px;color:#c7d3df}
.hot-strip-empty{font-size:12px;color:#9fb0c1}
@keyframes hm-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes hm-pass{from{transform:translateX(100vw)}to{transform:translateX(-100%)}}
@media (prefers-reduced-motion:reduce){.hm-track{animation:none!important}}
@media (max-width:560px){.hm-view{overflow-x:auto}}

/* ── 语言切换（中文 / English）与按语言归位 ── */
.lang-switch{display:flex;gap:8px;align-items:center;margin-bottom:10px}
.lang-switch .chips-label{color:var(--ink3);font-size:12.5px}
.lang-chip{min-width:64px}
body[data-lang="zh"] .rcard[data-lang="en"],
body[data-lang="en"] .rcard[data-lang="zh"],
body[data-lang="zh"] .topic[data-has-zh="0"],
body[data-lang="en"] .topic[data-has-en="0"],
body[data-lang="zh"] .theme[data-has-zh="0"],
body[data-lang="en"] .theme[data-has-en="0"]{display:none}
.ph{display:none}
body[data-lang="zh"] .ph-zh{display:block}
body[data-lang="en"] .ph-en{display:block}
.theme-ph{padding:16px 18px;background:var(--card);border:1px dashed var(--line);
  border-radius:var(--radius);color:var(--ink2);font-size:13.5px}
.missing-list{margin-top:10px;font-size:13px;color:var(--ink2)}
.missing-list b{color:var(--ink3);font-weight:600}
"""

# 语言切换前端逻辑（index / reader 共用；__LANG_WRAP__ 由页面注入实际控件 id）。
# 无 JS 时 body[data-lang="zh"] 默认只显示中文卡片，英文占位不可见（渐进增强）。
_LANG_JS = """\
  var I18N = {
    zh: {themes:'主题', links:'业务线', reports:'报告', types:'类型',
         filterTheme:'主题', allThemes:'全部主题', allTypes:'全部类型',
         lang:'语言', latestMonth:'最新月报', search:'搜索主题 / 报告标题…',
         noResult:'未找到匹配的报告，请调整关键词或筛选条件。',
         skipLink:'跳到主要内容', hotCardLabel:'专题报告', hotEmpty:'暂无热点专题',
         readerSub:'阅读器', reportList:'报告列表',
         emptyTitle:'请从左侧选择一份报告开始阅读',
         emptySub:'使用搜索或筛选快速定位主题与类型',
         backTop:'回到顶部', openMenu:'打开报告列表',
         feedbackLabel:'反馈 / 纠错'},
    en: {themes:'Themes', links:'Topics', reports:'Reports', types:'Types',
         filterTheme:'Theme', allThemes:'All themes', allTypes:'All types',
         lang:'Language', latestMonth:'Latest monthly', search:'Search themes / report titles…',
         noResult:'No matching reports. Adjust keywords or filters.',
         skipLink:'Skip to main content', hotCardLabel:'Topic Report', hotEmpty:'No hot topics yet',
         readerSub:'Reader', reportList:'Reports',
         emptyTitle:'Select a report from the left to start reading',
         emptySub:'Use search or filters to locate themes and types',
         backTop:'Back to top', openMenu:'Open report list',
         feedbackLabel:'Feedback / Corrections'}
  };
  function i18nApply(lang) {
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (I18N[lang][k] != null) { el.textContent = I18N[lang][k]; }
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-placeholder');
      if (I18N[lang][k] != null) { el.setAttribute('placeholder', I18N[lang][k]); }
    });
    document.querySelectorAll('[data-zh]').forEach(function (el) {
      if (el.hasAttribute('data-stat')) { return; }
      var v = lang === 'en' ? el.getAttribute('data-en') : el.getAttribute('data-zh');
      if (v != null) { el.textContent = v; }
    });
    document.querySelectorAll('[data-aria-zh][data-aria-en]').forEach(function (el) {
      var v = lang === 'en' ? el.getAttribute('data-aria-en') : el.getAttribute('data-aria-zh');
      if (v != null) { el.setAttribute('aria-label', v); }
    });
    document.querySelectorAll('[data-title-zh][data-title-en]').forEach(function (el) {
      var v = lang === 'en' ? el.getAttribute('data-title-en') : el.getAttribute('data-title-zh');
      if (v != null) { el.setAttribute('title', v); }
    });
    // HTML 级双语切换（仅用于含 <code> 等标记的固定服务端文案）
    document.querySelectorAll('[data-html-zh][data-html-en]').forEach(function (el) {
      var v = lang === 'en' ? el.getAttribute('data-html-en') : el.getAttribute('data-html-zh');
      if (v != null) { el.innerHTML = v; }
    });
  }
  function statsApply(lang) {
    if (!window.HUB_STATS) { return; }
    document.querySelectorAll('[data-stat]').forEach(function (el) {
      var s = window.HUB_STATS[lang];
      var k = el.getAttribute('data-stat');
      if (s && s[k] != null) { el.textContent = s[k]; }
    });
  }
  function countText(lang, topics, reports) {
    return lang === 'en'
      ? (topics + ' topics · ' + reports + ' reports')
      : ('共 ' + topics + ' 个业务线 · ' + reports + ' 份报告');
  }
  function suffixText(lang, key) {
    if (lang === 'en') { return key === 'reports' ? ' reports' : ' topics'; }
    return key === 'reports' ? ' 份报告' : ' 个业务线';
  }
  function setLang(lang, silent) {
    document.body.setAttribute('data-lang', lang);
    document.documentElement.setAttribute('lang', lang === 'en' ? 'en' : 'zh-CN');
    document.querySelectorAll('.lang-chip').forEach(function (c) {
      var on = c.getAttribute('data-lang') === lang;
      c.classList.toggle('on', on);
      c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    i18nApply(lang);
    statsApply(lang);
    // 保持筛选状态语言与视图一致（state 在初始化调用时可能尚未定义）
    if (typeof state !== 'undefined') { state.lang = lang; }
    if (!silent && history.replaceState) { history.replaceState(null, '', '#lang=' + lang); }
    // 语言切换后刷新计数 / 空态文案与可见性（延迟到初始化变量就绪）；初始化不触发。
    if (!silent && typeof applyFilter === 'function') { setTimeout(applyFilter, 0); }
  }
  var langWrap = document.getElementById('__LANG_WRAP__');
  if (langWrap) {
    langWrap.addEventListener('click', function (e) {
      var b = e.target.closest('.lang-chip');
      if (b) { setLang(b.getAttribute('data-lang')); }
    });
  }
  var langHash = (location.hash || '').match(/^#lang=(zh|en)$/);
  setLang(langHash ? langHash[1] : 'en', true);
"""

_SCRIPT = """\
(function () {
""" + _LANG_JS + """\
  var qInput = document.getElementById('hub-search');
  var countEl = document.getElementById('hub-count');
  var noResult = document.createElement('div');
  noResult.className = 'noresult';
  noResult.textContent = '未找到匹配的报告，请调整关键词或筛选条件。';
  noResult.style.display = 'none';
  document.querySelector('.main').appendChild(noResult);

  var state = { q: '', theme: 'all', type: 'all', lang: document.body.getAttribute('data-lang') || 'en' };

  function applyFilter() {
    var visibleReports = 0;
    var visibleTopics = 0;
    document.querySelectorAll('.topic').forEach(function (topicEl) {
      var okTheme = state.theme === 'all' || topicEl.dataset.theme === state.theme;
      var okType = state.type === 'all' || topicEl.dataset.type === state.type;
      var shownInTopic = 0;
      topicEl.querySelectorAll('.rcard').forEach(function (card) {
        var idx = state.lang === 'en'
          ? (card.dataset.searchEn || card.dataset.search || '')
          : (card.dataset.searchZh || card.dataset.search || '');
        var okQ = !state.q || idx.indexOf(state.q) >= 0;
        var okLang = card.dataset.lang === state.lang;
        var show = okTheme && okType && okQ && okLang;
        card.style.display = show ? '' : 'none';
        if (show) { shownInTopic++; visibleReports++; }
      });
      var topicVisible = shownInTopic > 0;
      topicEl.style.display = topicVisible ? '' : 'none';
      if (topicVisible) visibleTopics++;
      var tc = topicEl.querySelector('.js-topic-count');
      if (tc) tc.textContent = shownInTopic + suffixText(state.lang, 'reports');
    });
    document.querySelectorAll('.group').forEach(function (g) {
      var shown = Array.prototype.filter.call(
        g.querySelectorAll('.topic'), function (t) { return t.style.display !== 'none'; }).length;
      g.style.display = shown ? '' : 'none';
    });
    document.querySelectorAll('.theme').forEach(function (th) {
      var shown = Array.prototype.filter.call(
        th.querySelectorAll('.topic'), function (t) { return t.style.display !== 'none'; }).length;
      th.style.display = shown ? '' : 'none';
      var rc = th.querySelector('.js-theme-count');
      if (rc) rc.textContent = shown + suffixText(state.lang, 'topics');
    });
    // 仅在筛选 / 搜索时自动展开「更多」（初始加载保持折叠）
    if (state.q || state.theme !== 'all' || state.type !== 'all') {
      document.querySelectorAll('.more').forEach(function (d) {
        var hasMatch = Array.prototype.filter.call(
          d.querySelectorAll('.rcard'), function (c) { return c.style.display !== 'none'; }).length > 0;
        if (hasMatch) { d.open = true; }
      });
    }
    noResult.textContent = I18N[state.lang].noResult;
    noResult.style.display = visibleReports ? 'none' : '';
    countEl.textContent = countText(state.lang, visibleTopics, visibleReports);
  }

  var t;
  qInput.addEventListener('input', function () {
    clearTimeout(t);
    t = setTimeout(function () {
      state.q = qInput.value.trim().toLowerCase();
      applyFilter();
    }, 120);
  });

  function bindChips(wrapId, key) {
    var wrap = document.getElementById(wrapId);
    wrap.addEventListener('click', function (e) {
      var btn = e.target.closest('.chip');
      if (!btn) return;
      wrap.querySelectorAll('.chip').forEach(function (c) {
        c.classList.remove('on');
        c.setAttribute('aria-pressed', 'false');
      });
      btn.classList.add('on');
      btn.setAttribute('aria-pressed', 'true');
      state[key] = btn.dataset[key];
      applyFilter();
    });
  }
  bindChips('chips-topic', 'theme');
  bindChips('chips-type', 'type');

  var totop = document.getElementById('totop');
  window.addEventListener('scroll', function () {
    totop.classList.toggle('show', window.scrollY > 400);
  });
  totop.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
  window.addEventListener('beforeprint', function () {
    document.querySelectorAll('.more').forEach(function (d) { d.open = true; });
  });

  (function () {  // 热点跑马灯：按浏览器时间过滤过期、最多 3 条、左→右循环
    var box = document.getElementById('hotMarquee');
    var view = box && box.querySelector('.hm-view');
    var track = document.getElementById('hmTrack');
    if (!box || !view || !track) { return; }
    var now = Date.now();
    var items = Array.prototype.filter.call(
      track.querySelectorAll('.hot-card'), function (a) {
        var exp = a.getAttribute('data-expires');
        return !exp || new Date(exp + 'T00:00:00Z').getTime() > now;
      }).slice(0, 3);
    if (!items.length) { box.style.display = 'none'; return; }  // 无条目：整行留空
    track.innerHTML = '';
    function put(a) { track.appendChild(a.cloneNode(true)); }
    if (items.length >= 2) {          // ≥2 条：复制一份实现无缝循环
      items.forEach(put);
      items.forEach(put);
      view.style.overflow = 'hidden';
      track.style.setProperty('--hm-dur', (12 * items.length) + 's');  // 约 12s/条
    } else {
      items.forEach(put);              // 单条：不复制；单卡自右向左周期性掠过（12s/圈）
      view.style.overflow = 'hidden';
      track.style.animation = 'hm-pass 12s linear infinite';
    }
  })();

  applyFilter();
})();
"""

# 阅读器专属样式：直接拼在 _STYLE 之后，复用主页全部设计令牌与公共组件
# （筛选栏 / chips / rcard / 页脚 / 回顶），仅追加阅读器特有布局与响应式规则。
_READER_STYLE = """\

/* ── 阅读器：头部 ── */
body{display:flex;flex-direction:column;height:100vh;overflow:hidden}
.reader-head{background:linear-gradient(128deg,#0f2338 0%,#16324f 52%,#2f5597 100%);
  color:#fff;padding:14px 24px;flex:0 0 auto}
.reader-head-inner{max-width:1240px;margin:0 auto;display:flex;align-items:center;
  gap:12px;flex-wrap:wrap}
.reader-brand{display:flex;align-items:baseline;gap:8px;font-size:17px;font-weight:700;
  letter-spacing:.3px;min-width:0}
.reader-brand .brand-link{color:#fff;white-space:nowrap}
.reader-brand .brand-link:hover{text-decoration:underline}
.reader-brand .brand-sep{opacity:.55;font-weight:400}
.reader-brand .brand-sub{font-size:12.5px;font-weight:400;opacity:.85;white-space:nowrap}
.reader-head-stats{margin-left:auto;font-size:12px;color:rgba(255,255,255,.88);
  white-space:nowrap;font-variant-numeric:tabular-nums}
.menu-btn{display:none;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);
  color:#fff;border-radius:var(--radius-sm);width:36px;height:32px;font-size:16px;
  line-height:1;cursor:pointer;font-family:inherit}
.menu-btn:hover{background:rgba(255,255,255,.24)}

/* ── 阅读器：阅读区布局 ── */
.reader-body{flex:1;min-height:0;display:grid;
  grid-template-columns:300px 1fr;grid-template-rows:minmax(0,1fr)}
.sidebar{background:var(--bg);border-right:1px solid var(--line);overflow-y:auto;
  min-height:0;padding-bottom:20px}
.sidebar-head{position:sticky;top:0;z-index:5;background:rgba(244,246,249,.95);
  backdrop-filter:blur(6px);border-bottom:1px solid var(--line);padding:10px 16px;
  font-size:13px;font-weight:600;color:var(--navy);display:flex;align-items:center;
  justify-content:space-between;gap:8px}
.sidebar-head .count{font-weight:400;color:var(--ink3)}
.sidebar-nav{padding:2px 12px 0}
.sidebar-nav .theme{margin-bottom:4px}
.sidebar-nav .theme-head{margin:12px 0 2px}
.sidebar-nav .theme-head h2{font-size:14px}
.sidebar-nav .group{margin:0}
.sidebar-nav .group-head{margin:8px 0 0}
.sidebar-nav .group-head h3{font-size:12.5px;color:var(--navy2)}
.sidebar-nav .topic{margin:6px 0 2px;scroll-margin-top:0}
.sidebar-nav .topic-head{border-left-width:3px;padding:1px 0 1px 9px;margin:0 0 5px}
.sidebar-nav .topic-head h3{font-size:13px}
.sidebar-nav .topic-head .badge{font-size:10px;padding:0 5px}
.sidebar-nav .topic-head .count{font-size:10.5px}
.sidebar-nav .reports{display:block;margin:0}
.sidebar-nav .rcard{padding:9px 11px;gap:4px;cursor:pointer}
.sidebar-nav .rcard h4{font-size:13px;line-height:1.45}
.sidebar-nav .rcard .path{font-size:10px}
.sidebar-nav .rcard.active{border-color:var(--navy2);box-shadow:var(--shadow-md)}
.sidebar-nav .noresult{padding:18px 8px;font-size:12.5px;text-align:center}
.sidebar-nav .more>summary{font-size:12px;padding:5px 8px}
.reader-main{position:relative;min-width:0;min-height:0;background:var(--bg)}
.reader-main iframe{width:100%;height:100%;border:0;display:block;background:var(--card)}
.empty{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;
  justify-content:center;gap:6px;color:var(--ink3);text-align:center;padding:20px;
  font-size:13.5px}
.empty[hidden]{display:none}
.empty-icon{font-size:34px;opacity:.5;line-height:1}
.overlay{display:none}

/* ── 阅读器：响应式（断点与主页一致） ── */
@media (max-width:960px){
  .reader-head{padding:12px 14px}
  .reader-head-stats{display:none}
  .menu-btn{display:block}
  .reader-body{grid-template-columns:1fr}
  .sidebar{position:fixed;top:0;left:0;bottom:0;width:300px;max-width:84vw;z-index:60;
    transform:translateX(-102%);transition:transform var(--transition);
    box-shadow:var(--shadow-lg);border-right:1px solid var(--line)}
  .sidebar.open{transform:translateX(0)}
  .overlay{display:block;position:fixed;inset:0;background:rgba(15,35,56,.45);z-index:55;
    opacity:0;pointer-events:none;transition:opacity var(--transition)}
  .overlay.show{opacity:1;pointer-events:auto}
}
@media (max-width:560px){
  .reader-brand{font-size:15px}
  .sidebar{width:280px}
}
@media print{
  .reader-head,.sidebar,.overlay,.totop,.skip-link{display:none}
  body{height:auto;overflow:visible}
  .reader-body{display:block}
}
"""

_READER_SCRIPT = """\
(function () {
""" + _LANG_JS + """\
  var qInput = document.getElementById('reader-search');
  var countEl = document.getElementById('reader-count');
  var sidebarCountEl = document.getElementById('sidebar-count');
  var frame = document.getElementById('frame');
  var emptyEl = document.getElementById('empty');
  var sidebar = document.getElementById('sidebar');
  var overlay = document.getElementById('overlay');
  var menuBtn = document.getElementById('menuBtn');
  var nav = document.getElementById('sidebar-nav');

  var noResult = document.createElement('div');
  noResult.className = 'noresult';
  noResult.textContent = '未找到匹配的报告，请调整关键词或筛选条件。';
  noResult.style.display = 'none';
  nav.appendChild(noResult);

  var state = { q: '', theme: 'all', type: 'all', lang: document.body.getAttribute('data-lang') || 'en' };

  function applyFilter() {
    var visibleReports = 0;
    var visibleTopics = 0;
    nav.querySelectorAll('.topic').forEach(function (topicEl) {
      var okTheme = state.theme === 'all' || topicEl.dataset.theme === state.theme;
      var okType = state.type === 'all' || topicEl.dataset.type === state.type;
      var shownInTopic = 0;
      topicEl.querySelectorAll('.rcard').forEach(function (card) {
        var idx = state.lang === 'en'
          ? (card.dataset.searchEn || card.dataset.search || '')
          : (card.dataset.searchZh || card.dataset.search || '');
        var okQ = !state.q || idx.indexOf(state.q) >= 0;
        var okLang = card.dataset.lang === state.lang;
        var show = okTheme && okType && okQ && okLang;
        card.style.display = show ? '' : 'none';
        if (show) { shownInTopic++; visibleReports++; }
      });
      var topicVisible = shownInTopic > 0;
      topicEl.style.display = topicVisible ? '' : 'none';
      if (topicVisible) visibleTopics++;
      var tc = topicEl.querySelector('.js-topic-count');
      if (tc) tc.textContent = shownInTopic + suffixText(state.lang, 'reports');
    });
    nav.querySelectorAll('.group').forEach(function (g) {
      var shown = Array.prototype.filter.call(
        g.querySelectorAll('.topic'), function (t) { return t.style.display !== 'none'; }).length;
      g.style.display = shown ? '' : 'none';
    });
    nav.querySelectorAll('.theme').forEach(function (th) {
      var shown = Array.prototype.filter.call(
        th.querySelectorAll('.topic'), function (t) { return t.style.display !== 'none'; }).length;
      th.style.display = shown ? '' : 'none';
      var rc = th.querySelector('.js-theme-count');
      if (rc) rc.textContent = shown + suffixText(state.lang, 'topics');
    });
    // 仅在筛选 / 搜索时自动展开「更多」（初始加载保持折叠）
    if (state.q || state.theme !== 'all' || state.type !== 'all') {
      nav.querySelectorAll('.more').forEach(function (d) {
        var hasMatch = Array.prototype.filter.call(
          d.querySelectorAll('.rcard'), function (c) { return c.style.display !== 'none'; }).length > 0;
        if (hasMatch) { d.open = true; }
      });
    }
    noResult.textContent = I18N[state.lang].noResult;
    noResult.style.display = visibleReports ? 'none' : '';
    countEl.textContent = countText(state.lang, visibleTopics, visibleReports);
    if (sidebarCountEl) sidebarCountEl.textContent = visibleReports + suffixText(state.lang, 'reports');
  }

  var t;
  qInput.addEventListener('input', function () {
    clearTimeout(t);
    t = setTimeout(function () {
      state.q = qInput.value.trim().toLowerCase();
      applyFilter();
    }, 120);
  });

  function bindChips(wrapId, key) {
    var wrap = document.getElementById(wrapId);
    wrap.addEventListener('click', function (e) {
      var btn = e.target.closest('.chip');
      if (!btn) return;
      wrap.querySelectorAll('.chip').forEach(function (c) {
        c.classList.remove('on');
        c.setAttribute('aria-pressed', 'false');
      });
      btn.classList.add('on');
      btn.setAttribute('aria-pressed', 'true');
      state[key] = btn.dataset[key];
      applyFilter();
    });
  }
  bindChips('reader-chips-topic', 'theme');
  bindChips('reader-chips-type', 'type');

  function closeDrawer() {
    sidebar.classList.remove('open');
    overlay.classList.remove('show');
    menuBtn.setAttribute('aria-expanded', 'false');
  }

  function openDrawer() {
    sidebar.classList.add('open');
    overlay.classList.add('show');
    menuBtn.setAttribute('aria-expanded', 'true');
  }

  menuBtn.addEventListener('click', function () {
    if (sidebar.classList.contains('open')) { closeDrawer(); } else { openDrawer(); }
  });
  overlay.addEventListener('click', closeDrawer);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeDrawer(); }
  });

  function selectReport(path, title) {
    frame.src = path;
    emptyEl.hidden = true;
    nav.querySelectorAll('.rcard').forEach(function (c) {
      c.classList.toggle('active', c.dataset.path === path);
    });
    if (history.replaceState) {
      history.replaceState(null, '', '?report=' + encodeURIComponent(path) + location.hash);
    }
    if (title) {
      document.title = title + ' · __SITE_BRAND__' + (state.lang === 'en' ? ' · Reader' : ' · 阅读器');
    }
    closeDrawer();
    var active = nav.querySelector('.rcard.active');
    if (active && active.scrollIntoView) { active.scrollIntoView({ block: 'nearest' }); }
  }

  nav.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="?report="]');
    if (!a) return;
    e.preventDefault();
    var card = a.closest('.rcard');
    if (!card) return;
    selectReport(card.dataset.path, a.textContent.trim());
  });

  // 初始加载：?report=<路径>（仅接受列表内已知报告，避免任意 src 注入）
  var p = new URLSearchParams(location.search).get('report');
  if (p) {
    var cards = nav.querySelectorAll('.rcard');
    for (var i = 0; i < cards.length; i++) {
      if (cards[i].dataset.path === p) {
        var a = cards[i].querySelector('a');
        selectReport(p, a ? a.textContent.trim() : '');
        break;
      }
    }
  }

  // 阅读器为 app-shell（外层不滚动）：回顶按钮作用于侧栏与报告内容
  var totop = document.getElementById('totop');
  sidebar.addEventListener('scroll', function () {
    totop.classList.toggle('show', sidebar.scrollTop > 400);
  });
  totop.addEventListener('click', function () {
    sidebar.scrollTo({ top: 0, behavior: 'smooth' });
    try { frame.contentWindow.scrollTo({ top: 0, behavior: 'smooth' }); } catch (e) {}
  });
  window.addEventListener('beforeprint', function () {
    nav.querySelectorAll('.more').forEach(function (d) { d.open = true; });
  });

  applyFilter();
})();
"""


@dataclass
class ReportEntry:
    cycle: str
    period: str
    path: str
    title: str
    lang: str = "zh"  # zh | en（按 reports/en/ 路径判定）


@dataclass
class Topic:
    rel: str
    region: str
    name: str
    type_id: str
    type_name: str
    reports: list[ReportEntry] = field(default_factory=list)
    theme: str = ""
    category: str = ""
    name_en: str = ""  # 业务线英文名（business-config {{TOPIC_EN}}），供 hub 英文视图
    type_name_en: str = ""  # 类型英文全称（template-registry 英文名称列）


@dataclass
class CycleGroup:
    """一个主题下某周期的展示分组（窗口切分结果）。"""

    cycle: str
    latest: str
    current: bool
    direct: list[ReportEntry] = field(default_factory=list)
    more: list[ReportEntry] = field(default_factory=list)


def group_topic_reports(topic: Topic) -> list[CycleGroup]:
    """按周期窗口切分主题报告 -> [CycleGroup]（月 → 季 → 年 → 基线 → 周报）。

    窗口锚点 = 该主题该周期的最新一期（确定性，不依赖墙钟）：
    - monthly：保留近 18 个月，最近 6 个月直接展示，更早的进「更多」完整展示；
    - quarterly：保留并展示近 24 个月（8 期）；
    - annual：展示近 60 个月的 5 份；
    - baseline / weekly：不限窗口，全部直接展示（不参与环比高亮）。
    超出保留窗口的报告不展示（由 archive_reports.py 归档）。
    """
    groups: list[CycleGroup] = []
    for cycle in dict.fromkeys(r.cycle for r in topic.reports):
        items = [r for r in topic.reports if r.cycle == cycle]
        latest = max(r.period for r in items)
        cfg = CYCLE_WINDOWS.get(cycle, {})
        retention = cfg.get("retention")
        direct_months = cfg.get("direct")
        max_reports = cfg.get("max_reports")
        direct: list[ReportEntry] = []
        more: list[ReportEntry] = []
        if max_reports:
            ordered = sorted(items, key=lambda r: r.period, reverse=True)
            direct = ordered[:max_reports]
        elif retention:
            end = period_months(latest)
            lo = end - (retention - 1)
            dlo = end - (direct_months - 1) if direct_months else None
            for r in items:
                pm = period_months(r.period)
                if pm < lo or pm > end:
                    continue
                if dlo is not None and pm < dlo:
                    more.append(r)
                else:
                    direct.append(r)
        else:
            direct = list(items)
        direct.sort(key=lambda r: r.period, reverse=True)
        more.sort(key=lambda r: r.period, reverse=True)
        groups.append(CycleGroup(cycle, latest, cycle in HIGHLIGHT_CYCLES, direct, more))
    order = {c: i for i, c in enumerate(CYCLE_ORDER)}
    groups.sort(key=lambda g: order.get(g.cycle, len(order)))
    return groups


def displayed_report_count(topics: list[Topic]) -> int:
    """窗口内展示的报告总数（不含超出保留窗口者）。"""
    return sum(len(g.direct) + len(g.more) for t in topics for g in group_topic_reports(t))


def global_base_period(topics: list[Topic]) -> str | None:
    """仓库内最新一期月报 period（如 2026-11）；无月报返回 None。

    仅作**展示**用途；「环比基期」只在存在上一期报告时才具意义（见 `has_previous_period`），
    避免向读者暗示存在实际不存在的历史对比基准。
    """
    periods = [r.period for t in topics for r in t.reports if r.cycle == "monthly"]
    return max(periods) if periods else None


def has_previous_period(topic: Topic, report: ReportEntry) -> bool:
    """该主题是否存在与 report **同周期**的上一期报告（真实环比基期）。

    反例（2026-11-18 实测）：仓库仅有 2026-11 月报，hub 却标「环比基期 2026-10」，
    而 2026-10 报告并不存在——属算术虚构，会向读者放大信息差。
    """
    prev = prev_period(report.period)
    return any(r.cycle == report.cycle and r.period == prev for r in topic.reports)


def parse_type_names() -> dict[str, str]:
    """从 template-registry.md 第二节解析 类型 ID -> 类型名称（中文）。"""
    f = TEMPLATE_DIR / "template-registry.md"
    if not f.exists():
        return {}
    text = f.read_text(encoding="utf-8", errors="replace")
    m = TYPE_SECTION_RE.search(text)
    section = m.group(1) if m else text
    return {tid: name.strip() for tid, name in TYPE_ROW_RE.findall(section)}


def parse_type_names_en() -> dict[str, str]:
    """从 template-registry.md 第二节解析 类型 ID -> 英文名称（第 3 列）。"""
    f = TEMPLATE_DIR / "template-registry.md"
    if not f.exists():
        return {}
    text = f.read_text(encoding="utf-8", errors="replace")
    m = TYPE_SECTION_RE.search(text)
    section = m.group(1) if m else text
    return {tid: name.strip() for tid, name in TYPE_ROW_EN_RE.findall(section)}


def report_lang(rel: str) -> str:
    """报告语言：reports/en/ 下的镜像为英文，其余为中文（单一判定规则）。"""
    return "en" if "/reports/en/" in rel else "zh"


def topic_lang_counts(topic: Topic) -> dict[str, int]:
    counts = {"zh": 0, "en": 0}
    for r in topic.reports:
        counts[r.lang] = counts.get(r.lang, 0) + 1
    return counts


def theme_lang_stats(theme_topics: list[Topic]) -> dict[str, tuple[int, int]]:
    """某主题下各语言（业务线数, 报告数），供统计与占位渲染。"""
    out: dict[str, tuple[int, int]] = {}
    for lang in ("zh", "en"):
        sel = [t for t in theme_topics if any(r.lang == lang for r in t.reports)]
        n_reports = sum(sum(1 for r in t.reports if r.lang == lang) for t in sel)
        out[lang] = (len(sel), n_reports)
    return out


def global_lang_stats(topics: list[Topic]) -> dict[str, dict[str, int]]:
    """全站各语言统计：主题数 / 业务线数 / 报告数 / 类型数（确定性，供 JS 切换）。"""
    out: dict[str, dict[str, int]] = {}
    for lang in ("zh", "en"):
        sel = [t for t in topics if any(r.lang == lang for r in t.reports)]
        out[lang] = {
            "themes": len(group_by_theme(sel)),
            "links": len(sel),
            "reports": sum(sum(1 for r in t.reports if r.lang == lang) for t in sel),
            "types": len({t.type_id for t in sel if t.type_id}),
        }
    return out


def visible_types(topics: list[Topic]) -> list[tuple[str, str]]:
    """筛选栏类型 chips 清单：仅当前**有报告**的类型（按注册表顺序）。

    无报告的类型默认不展示（避免空展误导）；一旦产出首份报告即自动出现，
    无需改代码。reader 与 hub 共用本函数。
    """
    active = {t.type_id for t in topics if t.reports and t.type_id}
    return [(tid, tname) for tid, tname in parse_type_names().items() if tid in active]


def parse_business_meta(config_path: Path) -> tuple[str | None, str | None, str | None, str | None]:
    """解析 business-config.md 的 {{REGION}} / {{TOPIC}} / {{TOPIC_EN}} / 类型模板引用。"""
    if not config_path.exists():
        return None, None, None, None
    text = config_path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"\{\{REGION\}\}\s*=\s*(.+)", text)
    region = m.group(1).strip() if m else None
    m = re.search(r"\{\{TOPIC\}\}\s*=\s*(.+)", text)
    topic = m.group(1).strip() if m else None
    m = re.search(r"\{\{TOPIC_EN\}\}\s*=\s*(.+)", text)
    topic_en = m.group(1).strip() if m else None
    m = TYPE_REF_RE.search(text)
    type_id = m.group(1) if m else None
    return region, topic, type_id, topic_en


def collect_topics() -> list[Topic]:
    """自动发现全部业务线（主题）与其报告。"""
    type_names = parse_type_names()
    type_names_en = parse_type_names_en()
    topics: list[Topic] = []
    for b in iter_business_dirs():
        region, name, type_id, name_en = parse_business_meta(b.path / "prompts" / "business-config.md")
        region = region or b.region
        name = name or b.property_type
        name_en = name_en or ""
        type_id = type_id or ""
        type_name = type_names.get(type_id, type_id or "未分类")
        type_name_en = type_names_en.get(type_id, "")
        reports: list[ReportEntry] = []
        for ref in iter_business_reports(b, include_archives=False, include_legacy=False):
            if ref.category != "report" or not ref.cycle:
                continue
            text = (ROOT / ref.rel).read_text(encoding="utf-8", errors="replace")
            reports.append(ReportEntry(ref.cycle, ref.period, ref.rel, report_title(text),
                                       lang=report_lang(ref.rel)))
        reports.sort(key=lambda e: e.period, reverse=True)
        topics.append(Topic(b.rel, region, name, type_id, type_name, reports,
                            theme=b.theme, category=b.category, name_en=name_en,
                            type_name_en=type_name_en))
    return topics


def group_by_theme(topics: list[Topic]) -> list[tuple[str, list[Topic]]]:
    """按一级主题分组（layout.json 声明顺序），保留业务线出现顺序。"""
    layout = load_layout()
    index: dict[str, int] = {}
    groups: list[tuple[str, list[Topic]]] = []
    for t in topics:
        if t.theme not in index:
            index[t.theme] = len(groups)
            groups.append((t.theme, []))
        groups[index[t.theme]][1].append(t)
    order = {name: i for i, name in enumerate(layout.themes)}
    groups.sort(key=lambda g: order.get(g[0], len(order)))
    return groups


def theme_has_grouping(theme: str) -> bool:
    """主题是否以 category 作分组层（声明了 subcategory 维度，如 tech）。"""
    return "subcategory" in load_layout().dimensions(theme)


def category_label(theme: str, category: str) -> str:
    """分组展示名：layout.json 的 category_names 优先，缺省回退 category 段。"""
    return load_layout().category_names.get(theme, {}).get(category, category)


def category_label_en(theme: str, category: str) -> str:
    """分组展示英文名：layout.json 的 category_names_en 优先，缺省回退 category 段。"""
    return load_layout().category_names_en.get(theme, {}).get(category, category)


def group_by_category(topics: list[Topic]) -> list[tuple[str, list[Topic]]]:
    """主题内按 category 分组，保留业务线出现顺序。"""
    groups: list[tuple[str, list[Topic]]] = []
    index: dict[str, int] = {}
    for t in topics:
        if t.category not in index:
            index[t.category] = len(groups)
            groups.append((t.category, []))
        groups[index[t.category]][1].append(t)
    return groups


def _esc(text: str) -> str:
    return html_mod.escape(text, quote=True)


def _reader_script() -> str:
    """阅读器脚本：注入站点品牌（_common.SITE_BRAND 单一事实源）。

    _READER_SCRIPT 内含 JS 大括号，不能整体作 f-string，故以占位符在渲染期替换。
    """
    return _READER_SCRIPT.replace("__SITE_BRAND__", _esc(SITE_BRAND))


def _search_text(topic: Topic, report: ReportEntry) -> tuple[str, str]:
    """搜索索引（按语言）：zh 用中文专有名，en 用英文专有名；标题 / 路径随报告自身语言。"""
    # 文本段统一小写以支持大小写不敏感搜索；路径段保持原始大小写
    # （文件名含 2026-Q3 等大小写敏感写法，且供链接校验精确匹配）。
    zh = (" ".join([
        topic.region, topic.name, topic.type_name, topic.rel,
        CYCLE_LABEL.get(report.cycle, report.cycle), report.period, report.title,
    ]).lower() + " " + report.path)
    en = (" ".join([
        topic.region, topic.name_en or topic.name,
        topic.type_name_en or topic.type_name, topic.rel,
        CYCLE_LABEL_EN.get(report.cycle, report.cycle), report.period, report.title,
    ]).lower() + " " + report.path)
    return zh, en


def _render_card(group: CycleGroup, report: ReportEntry, topic: Topic, reader: bool) -> str:
    """单张报告卡（hub 外链 / reader 站内阅读统一结构，含本期更新高亮）。

    信息区分度：同一周期分组下可能并列多份报告（如基线与月度同落一个期间），
    卡片须仅凭自身即可区分——row1 常驻「类型」标签，标题缺失时以「类型 · 期间」
    兜底，并把 region / type 写入 data 属性供筛选与机器判读。
    """
    label_zh = CYCLE_LABEL.get(report.cycle, report.cycle)
    label_en = CYCLE_LABEL_EN.get(report.cycle, report.cycle)
    short_zh = TYPE_SHORT.get(topic.type_id, topic.type_name)
    short_en = TYPE_SHORT_EN.get(topic.type_id, topic.type_name_en or topic.type_name)
    full_zh = topic.type_name
    full_en = topic.type_name_en or topic.type_name
    if report.title:
        link_text = _esc(report.title)
        link_attrs = ""
    else:
        # 标题缺失：按类型 + 期间兜底，并随语言视图切换（默认英文）
        zh_fb = _esc(f"{short_zh} · {report.period}")
        en_fb = _esc(f"{short_en} · {report.period}")
        link_text = en_fb
        link_attrs = f' data-zh="{zh_fb}" data-en="{en_fb}"'
    title = link_text
    badge = ""
    if group.current and report.period == group.latest:
        if has_previous_period(topic, report):
            prev = _esc(prev_period(report.period))
            badge = (
                f'<span class="tag tag-updated" data-zh="本期更新" data-en="Updated this cycle" '
                f'data-title-zh="本期更新 · 环比基期 {prev}" '
                f'data-title-en="Updated this cycle · prior period {prev}">Updated this cycle</span>'
            )
        else:
            badge = (
                '<span class="tag" data-zh="首期" data-en="First issue" '
                'data-title-zh="该周期首期报告，无环比基期" '
                'data-title-en="First report for this cycle; no prior-period comparison">'
                "First issue</span>"
            )
    row1 = (f'<div class="row1">{badge}'
            f'<span class="tag tag-type" data-zh="{_esc(short_zh)}" '
            f'data-en="{_esc(short_en)}" data-title-zh="{_esc(full_zh)}" '
            f'data-title-en="{_esc(full_en)}">{_esc(short_en)}</span>'
            f'<span class="tag" data-zh="{_esc(label_zh)}" '
            f'data-en="{_esc(label_en)}">{_esc(label_en)}</span>'
            f'<span class="period">{_esc(report.period)}</span></div>')
    search_zh, search_en = _search_text(topic, report)
    attrs = (f'data-region="{_esc(topic.region)}" data-type="{_esc(topic.type_id)}" '
             f'data-lang="{_esc(report.lang)}" '
             f'data-search="{_esc(search_zh)}" data-search-zh="{_esc(search_zh)}" '
             f'data-search-en="{_esc(search_en)}"')
    if reader:
        return (f'<article class="rcard" data-path="{_esc(report.path)}" {attrs}>'
                f"{row1}"
                f'<h4><a href="?report={_esc(report.path)}" title="{title}"'
                f'{link_attrs}>{link_text}</a></h4>'
                f'<div class="path">{_esc(report.path)}</div></article>')
    return (f'<article class="rcard" {attrs}>'
            f"{row1}"
            f'<h4><a href="{_esc(report.path)}" target="_blank" rel="noopener" '
            f'title="{title}"{link_attrs}>{link_text}</a></h4>'
            f'<div class="path">{_esc(report.path)}</div></article>')


def _render_cycle_group(group: CycleGroup, topic: Topic, reader: bool) -> list[str]:
    """一个周期分组：直接展示 + 「更多」折叠（原生 details，无 JS 可用）。"""
    label_zh = CYCLE_LABEL.get(group.cycle, group.cycle)
    label_en = CYCLE_LABEL_EN.get(group.cycle, group.cycle)
    flag = ""
    if group.current and group.direct and group.direct[0].period == group.latest:
        flag = ('<span class="cycle-flag" data-zh="本期更新" '
                'data-en="Updated this cycle">Updated this cycle</span>')
    parts = [
        '<div class="cycle">',
        f'<div class="cycle-head"><span class="cycle-name" data-zh="{_esc(label_zh)}" '
        f'data-en="{_esc(label_en)}">{_esc(label_en)}</span>{flag}</div>',
        '<div class="reports">',
    ]
    for r in group.direct:
        parts.append(_render_card(group, r, topic, reader))
    parts.append("</div>")
    if group.more:
        lo, hi = group.more[-1].period, group.more[0].period
        summary_zh = f"更多 {len(group.more)} 份 · {_esc(lo)} ~ {_esc(hi)}"
        summary_en = f"More: {len(group.more)} reports · {_esc(lo)} ~ {_esc(hi)}"
        parts.append(f'<details class="more"><summary data-zh="{summary_zh}" '
                     f'data-en="{summary_en}">{summary_en}</summary><div class="reports">')
        for r in group.more:
            parts.append(_render_card(group, r, topic, reader))
        parts.append("</div></details>")
    parts.append("</div>")
    return parts


def _render_topic(t: Topic, reader: bool) -> list[str]:
    """单条业务线区块：头部 + 周期分组。"""
    counts = topic_lang_counts(t)
    parts = [
        f'<section class="topic" id="topic-{_esc(t.rel.replace("/", "-"))}" '
        f'data-topic="{_esc(t.rel)}" data-theme="{_esc(t.theme)}" '
        f'data-category="{_esc(t.category)}" data-type="{_esc(t.type_id)}" '
        f'data-has-zh="{1 if counts["zh"] else 0}" '
        f'data-has-en="{1 if counts["en"] else 0}">'
    ]
    groups = [g for g in group_topic_reports(t) if g.direct or g.more]
    name_zh, name_en = t.name, (t.name_en or t.name)
    tn_zh, tn_en = t.type_name, (t.type_name_en or t.type_name)
    parts.append(
        f'<div class="topic-head"><h3 data-zh="{_esc(name_zh)}" '
        f'data-en="{_esc(name_en)}">{_esc(name_en)}</h3>'
        f'<span class="badge" data-zh="{_esc(tn_zh)}" '
        f'data-en="{_esc(tn_en)}">{_esc(tn_en)}</span>'
        f'<span class="count js-topic-count" data-zh="{counts["zh"]}" '
        f'data-en="{counts["en"]}">{counts["en"]} reports</span></div>'
    )
    if groups:
        for g in groups:
            parts.extend(_render_cycle_group(g, t, reader=reader))
    else:
        parts.append('<div class="noresult" data-zh="该业务线暂无已产出报告。" '
                     'data-en="No reports yet for this topic.">'
                     'No reports yet for this topic.</div>')
    parts.append("</section>")
    return parts


def _missing_list(theme_topics: list[Topic], lang: str) -> str:
    """当前语言缺失报告的业务线清单（占位提示，按语言视图显示）。"""
    def _name(t: Topic) -> str:
        return t.name if lang == "zh" else (t.name_en or t.name)

    names = [_name(t) for t in theme_topics if not any(r.lang == lang for r in t.reports)]
    if not names:
        return ""
    label = (f'以下业务线暂无中文报告：{"、".join(names)}。'
             if lang == "zh" else
             f'No English reports yet for: {", ".join(names)}.')
    cls = "ph-zh" if lang == "zh" else "ph-en"
    return f'<div class="missing-list {cls}"><b>{i18n_static("missing")}</b>{_esc(label)}</div>'


def i18n_static(key: str) -> str:
    """服务端固定文案（占位标题），与前端 I18N 词典一致。"""
    return {"missing": "占位 · ", "theme_ph_zh": "该主题暂无中文报告。",
            "theme_ph_en": "No reports in this language yet."}.get(key, "")


def _lang_switch(wrap_id: str) -> str:
    """语言切换控件（默认英文高亮；不再显示「语言 / Language」文字标签）。"""
    return (
        f'<div class="lang-switch" id="{wrap_id}" role="group" '
        'data-aria-zh="语言 / Language" data-aria-en="Language / 语言" '
        'aria-label="Language / 语言">'
        '<button class="chip lang-chip" data-lang="zh" aria-pressed="false">中文</button>'
        '<button class="chip lang-chip on" data-lang="en" aria-pressed="true">English</button>'
        "</div>"
    )


def _theme_ph(theme_id: str, theme_name: str, theme_name_en: str, lang: str) -> str:
    """整个主题在当前语言下无报告时的占位区块（对侧语言视图可见）。

    文本固定为对应语言（该区块只在相应 body[data-lang] 下显示），不参与 JS 文案切换。
    """
    if lang == "zh":
        name, text, cls = theme_name, "该主题暂无中文报告。", "ph-zh"
    else:
        name, text, cls = (theme_name_en or theme_name), "No reports in this language yet.", "ph-en"
    return (f'<section class="theme-ph {cls}" data-theme="{_esc(theme_id)}">'
            f"<h2>{_esc(name)}</h2><p>{text}</p></section>")


def _render_theme(theme_id: str, theme_name: str, theme_name_en: str,
                  theme_topics: list[Topic], reader: bool) -> list[str]:
    """一级主题区块：主题头 +（可选）category 分组 + 业务线。"""
    stats = theme_lang_stats(theme_topics)
    name_zh = theme_name
    name_en = theme_name_en or theme_name
    parts = [
        f'<section class="theme" data-theme="{_esc(theme_id)}" '
        f'data-has-zh="{1 if stats["zh"][0] else 0}" '
        f'data-has-en="{1 if stats["en"][0] else 0}">',
        f'<div class="theme-head"><h2 data-zh="{_esc(name_zh)}" '
        f'data-en="{_esc(name_en)}">{_esc(name_en)}</h2>'
        f'<span class="rcount js-theme-count" data-zh="{stats["zh"][0]}" '
        f'data-en="{stats["en"][0]}">{stats["en"][0]} topics</span></div>',
    ]
    if theme_has_grouping(theme_id):
        cat_order = list(load_layout().category_names.get(theme_id, {}))
        cat_groups = group_by_category(theme_topics)
        cat_groups.sort(key=lambda c: cat_order.index(c[0]) if c[0] in cat_order else len(cat_order))
        for cat, cat_topics in cat_groups:
            cat_zh = category_label(theme_id, cat)
            cat_en = category_label_en(theme_id, cat)
            parts.append(f'<section class="group" data-category="{_esc(cat)}">')
            parts.append(
                f'<div class="group-head"><h3 data-zh="{_esc(cat_zh)}" '
                f'data-en="{_esc(cat_en)}">{_esc(cat_en)}</h3></div>'
            )
            for t in cat_topics:
                parts.extend(_render_topic(t, reader))
            parts.append("</section>")
    else:
        for t in theme_topics:
            parts.extend(_render_topic(t, reader))
    for lang in ("zh", "en"):
        miss = _missing_list(theme_topics, lang)
        if miss:
            parts.append(miss)
    parts.append("</section>")
    return parts


def _hotnews_briefs() -> list[tuple[str, str, str]]:
    """读 hot-news-monitor/config/briefs/index.json（入库、确定性）；缺失返回空。"""
    path = ROOT / "hot-news-monitor" / "config" / "briefs" / "index.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    out = []
    for b in data.get("briefs", ()):
        if b.get("status", "active") != "active":
            continue
        title = str(b.get("title") or b.get("slug") or "")
        out.append((title, f'hot-news-monitor/dashboard/{b.get("out_name", "")}',
                    str(b.get("expires_at") or "")))
    return out


def _render_hot_marquee() -> list[str]:
    """统计行下方「热点事件跑马灯」：左→右循环；过期/限 3 条由前端按浏览器时间处理。"""
    briefs = _hotnews_briefs()
    cards = [
        f'<a class="hot-card" href="{_esc(h)}" title="{_esc(t)}"'
        + (f' data-expires="{_esc(e)}"' if e else '')
        + f'><b>{_esc(t)}</b><span data-i18n="hotCardLabel">Topic Report</span></a>'
        for t, h, e in briefs
    ]
    if not briefs:
        cards.append('<span class="hot-strip-empty" data-i18n="hotEmpty">No hot topics yet</span>')
    return [
        '<div class="hot-marquee" id="hotMarquee" data-aria-zh="热点事件追踪" '
        'data-aria-en="Hot Topics Tracker" aria-label="Hot Topics Tracker">',
        '<div class="hm-view">',
        '<div class="hm-track" id="hmTrack">',
        *cards,
        "</div>",
        "</div>",
        "</div>",
    ]


def _base_note(base: str) -> str:
    """最新月报提示（双语；tooltip 同步切换）。"""
    return (
        f'<span class="base-note" data-zh="最新月报 {_esc(base)}" '
        f'data-en="Latest monthly {_esc(base)}" '
        f'data-title-zh="仓库内最新一期月报；「本期更新 · 环比基期」仅在存在上一期报告时标注" '
        f'data-title-en="Latest monthly report in the repository; the prior-period comparison '
        f'label appears only when a previous issue exists" '
        f'title="Latest monthly {_esc(base)}">Latest monthly {_esc(base)}</span>'
    )


def _footer_html() -> str:
    """页脚（index / reader 共用）：生成说明用 HTML 级双语切换，反馈入口文本切换。"""
    gen = (
        '<p data-html-zh="由 <code>engine/tools/build_hub.py</code> 自动生成 · '
        '报告源文件见各业务线 <code>reports/</code> 目录" '
        'data-html-en="Generated by <code>engine/tools/build_hub.py</code> · '
        'Report sources live in each topic\'s <code>reports/</code> directory">'
        'Generated by <code>engine/tools/build_hub.py</code> · '
        'Report sources live in each topic\'s <code>reports/</code> directory</p>'
    )
    fb = (
        f'<a class="feedback-link" data-feedback="{FEEDBACK_ATTR}" href="{FEEDBACK_URL}" '
        'target="_blank" rel="noopener" data-i18n="feedbackLabel" data-zh="反馈 / 纠错">'
        "Feedback / Corrections</a>"
    )
    return f'<footer class="footer">{gen}<p>{fb}</p></footer>'


def render_hub(topics: list[Topic]) -> str:
    theme_groups = group_by_theme(topics)
    layout = load_layout()
    base = global_base_period(topics)
    base_note = _base_note(base) if base else ""
    stats = global_lang_stats(topics)
    type_names_en = parse_type_names_en()

    # 类型清单：仅有报告的类型（无报告类型不展示，产出报告后自动出现）
    all_types = visible_types(topics)

    parts = [
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
        f"<title>{_esc(SITE_BRAND)}</title>",
        f"<style>{_STYLE}</style>\n</head>\n<body data-lang=\"en\">",
        '<a class="skip-link" href="#main-content" data-i18n="skipLink">Skip to main content</a>',
        '<section class="hero">',
        '<div class="stats">',
        f'<div class="stat"><b data-stat="themes" data-zh="{stats["zh"]["themes"]}" data-en="{stats["en"]["themes"]}">{stats["en"]["themes"]}</b><span data-i18n="themes">Themes</span></div>',
        f'<div class="stat"><b data-stat="links" data-zh="{stats["zh"]["links"]}" data-en="{stats["en"]["links"]}">{stats["en"]["links"]}</b><span data-i18n="links">Topics</span></div>',
        f'<div class="stat"><b data-stat="reports" data-zh="{stats["zh"]["reports"]}" data-en="{stats["en"]["reports"]}">{stats["en"]["reports"]}</b><span data-i18n="reports">Reports</span></div>',
        f'<div class="stat"><b data-stat="types" data-zh="{stats["zh"]["types"]}" data-en="{stats["en"]["types"]}">{stats["en"]["types"]}</b><span data-i18n="types">Types</span></div>',
        "</div>",
        *_render_hot_marquee(),
        "</section>",
        '<div class="filterbar">',
        _lang_switch("hub-lang-switch"),
        '<input id="hub-search" type="search" placeholder="Search themes / report titles…" '
        'data-i18n-placeholder="search" data-aria-zh="搜索主题或报告" '
        'data-aria-en="Search themes or reports" aria-label="Search themes or reports">',
        '<div class="chips" id="chips-topic" role="group" '
        'data-aria-zh="主题筛选" data-aria-en="Filter by theme" aria-label="Filter by theme">',
        '<span class="chips-label" data-i18n="filterTheme">Theme</span>',
        '<button class="chip on" data-theme="all" aria-pressed="true" data-i18n="allThemes">All themes</button>',
    ]
    for theme_id, _theme_topics in theme_groups:
        theme_name = layout.themes.get(theme_id, (theme_id,))[0]
        theme_name_en = layout.theme_names_en.get(theme_id, "")
        parts.append(
            f'<button class="chip" data-theme="{_esc(theme_id)}" aria-pressed="false" '
            f'data-zh="{_esc(theme_name)}" data-en="{_esc(theme_name_en)}">'
            f'{_esc(theme_name_en)}</button>'
        )
    parts += [
        "</div>",
        '<div class="chips chips-type" id="chips-type" role="group" '
        'data-aria-zh="类型筛选" data-aria-en="Filter by type" aria-label="Filter by type">',
        '<button class="chip on" data-type="all" aria-pressed="true" data-i18n="allTypes">All types</button>',
    ]
    for tid, tname in all_types:
        short_zh = TYPE_SHORT.get(tid, tname)
        full_en = type_names_en.get(tid, "")
        short_en = TYPE_SHORT_EN.get(tid, full_en or tname)
        parts.append(
            f'<button class="chip" data-type="{_esc(tid)}" aria-pressed="false" '
            f'data-zh="{_esc(short_zh)}" data-en="{_esc(short_en)}" '
            f'data-title-zh="{_esc(tname)}" data-title-en="{_esc(full_en)}">'
            f'{_esc(short_en)}</button>'
        )
    parts += [
        "</div>",
        base_note,
        '<span class="count" id="hub-count"></span>',
        "</div>",
        '<main class="main" id="main-content">',
    ]

    if not topics:
        parts.append('<p data-zh="暂无已产出报告。" data-en="No reports yet.">No reports yet.</p>')

    for theme_id, theme_topics in theme_groups:
        theme_name = layout.themes.get(theme_id, (theme_id,))[0]
        theme_name_en = layout.theme_names_en.get(theme_id, "")
        tstats = theme_lang_stats(theme_topics)
        if not tstats["zh"][0]:
            parts.append(_theme_ph(theme_id, theme_name, theme_name_en, "zh"))
        parts.extend(_render_theme(theme_id, theme_name, theme_name_en, theme_topics, reader=False))
        if not tstats["en"][0]:
            parts.append(_theme_ph(theme_id, theme_name, theme_name_en, "en"))

    parts += [
        "</main>",
        _footer_html(),
        '<button class="totop" id="totop" data-aria-zh="回到顶部" '
        'data-aria-en="Back to top" aria-label="Back to top">↑</button>',
        f"<script>window.HUB_STATS={json.dumps(stats, ensure_ascii=False, sort_keys=True)};</script>",
        f"<script>{_SCRIPT.replace('__LANG_WRAP__', 'hub-lang-switch')}</script>",
        "</body>\n</html>",
    ]
    return "\n".join(parts)


def render_reader(topics: list[Topic]) -> str:
    """在线阅读器：与 index.html 同一设计系统（_navy 渐变头部 + sticky 筛选栏 +
    侧栏报告列表 + iframe 阅读区），复用主页公共组件与交互逻辑。"""
    theme_groups = group_by_theme(topics)
    layout = load_layout()
    all_types = visible_types(topics)
    base = global_base_period(topics)
    base_note = _base_note(base) if base else ""
    stats = global_lang_stats(topics)
    type_names_en = parse_type_names_en()

    parts = [
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
        f"<title>{_esc(SITE_BRAND)} · Reader</title>",
        f"<style>{_STYLE}{_READER_STYLE}</style>\n</head>\n<body data-lang=\"en\">",
        '<a class="skip-link" href="#main-content" data-i18n="skipLink">Skip to main content</a>',
        '<header class="reader-head">',
        '<div class="reader-head-inner">',
        '<div class="reader-brand">',
        f'<a class="brand-link" href="index.html">{_esc(SITE_BRAND)}</a>',
        '<span class="brand-sep">·</span><span class="brand-sub" data-i18n="readerSub">Reader</span>',
        "</div>",
        f'<div class="reader-head-stats" id="reader-head-stats">'
        f'<span data-stat="themes" data-zh="{stats["zh"]["themes"]}" data-en="{stats["en"]["themes"]}">{stats["en"]["themes"]}</span> '
        f'<span data-i18n="themes">Themes</span> · '
        f'<span data-stat="links" data-zh="{stats["zh"]["links"]}" data-en="{stats["en"]["links"]}">{stats["en"]["links"]}</span> '
        f'<span data-i18n="links">Topics</span> · '
        f'<span data-stat="reports" data-zh="{stats["zh"]["reports"]}" data-en="{stats["en"]["reports"]}">{stats["en"]["reports"]}</span> '
        f'<span data-i18n="reports">Reports</span> · '
        f'<span data-stat="types" data-zh="{stats["zh"]["types"]}" data-en="{stats["en"]["types"]}">{stats["en"]["types"]}</span> '
        f'<span data-i18n="types">Types</span></div>',
        '<button class="menu-btn" id="menuBtn" data-aria-zh="打开报告列表" '
        'data-aria-en="Open report list" aria-label="Open report list" '
        'aria-expanded="false" aria-controls="sidebar">☰</button>',
        "</div>",
        "</header>",
        '<div class="filterbar">',
        _lang_switch("reader-lang-switch"),
        '<input id="reader-search" type="search" placeholder="Search themes / report titles…" '
        'data-i18n-placeholder="search" data-aria-zh="搜索主题或报告" '
        'data-aria-en="Search themes or reports" aria-label="Search themes or reports">',
        '<div class="chips" id="reader-chips-topic" role="group" '
        'data-aria-zh="主题筛选" data-aria-en="Filter by theme" aria-label="Filter by theme">',
        '<span class="chips-label" data-i18n="filterTheme">Theme</span>',
        '<button class="chip on" data-theme="all" aria-pressed="true" data-i18n="allThemes">All themes</button>',
    ]
    for theme_id, _theme_topics in theme_groups:
        theme_name = layout.themes.get(theme_id, (theme_id,))[0]
        theme_name_en = layout.theme_names_en.get(theme_id, "")
        parts.append(
            f'<button class="chip" data-theme="{_esc(theme_id)}" '
            f'aria-pressed="false" data-zh="{_esc(theme_name)}" '
            f'data-en="{_esc(theme_name_en)}">{_esc(theme_name_en)}</button>'
        )
    parts += [
        "</div>",
        '<div class="chips chips-type" id="reader-chips-type" role="group" '
        'data-aria-zh="类型筛选" data-aria-en="Filter by type" aria-label="Filter by type">',
        '<button class="chip on" data-type="all" aria-pressed="true" data-i18n="allTypes">All types</button>',
    ]
    for tid, tname in all_types:
        short_zh = TYPE_SHORT.get(tid, tname)
        full_en = type_names_en.get(tid, "")
        short_en = TYPE_SHORT_EN.get(tid, full_en or tname)
        parts.append(
            f'<button class="chip" data-type="{_esc(tid)}" aria-pressed="false" '
            f'data-zh="{_esc(short_zh)}" data-en="{_esc(short_en)}" '
            f'data-title-zh="{_esc(tname)}" data-title-en="{_esc(full_en)}">'
            f'{_esc(short_en)}</button>'
        )
    parts += [
        "</div>",
        base_note,
        '<span class="count" id="reader-count"></span>',
        "</div>",
        '<div class="reader-body">',
        '<aside class="sidebar" id="sidebar" data-aria-zh="报告列表" '
        'data-aria-en="Reports" aria-label="Reports">',
        '<div class="sidebar-head"><span data-i18n="reportList">Reports</span>'
        '<span class="count" id="sidebar-count"></span></div>',
        '<nav class="sidebar-nav" id="sidebar-nav">',
    ]

    if not topics:
        parts.append('<div class="noresult" data-zh="暂无已产出报告。" '
                     'data-en="No reports yet.">No reports yet.</div>')

    for theme_id, theme_topics in theme_groups:
        theme_name = layout.themes.get(theme_id, (theme_id,))[0]
        theme_name_en = layout.theme_names_en.get(theme_id, "")
        tstats = theme_lang_stats(theme_topics)
        if not tstats["zh"][0]:
            parts.append(_theme_ph(theme_id, theme_name, theme_name_en, "zh"))
        parts.extend(_render_theme(theme_id, theme_name, theme_name_en, theme_topics, reader=True))
        if not tstats["en"][0]:
            parts.append(_theme_ph(theme_id, theme_name, theme_name_en, "en"))

    parts += [
        "</nav>",
        "</aside>",
        '<div class="overlay" id="overlay"></div>',
        '<main class="reader-main" id="main-content">',
        '<iframe id="frame" title="Report content" data-aria-zh="报告内容" '
        'data-aria-en="Report content"></iframe>',
        '<div class="empty" id="empty">',
        '<div class="empty-icon">📄</div>',
        '<p data-i18n="emptyTitle">Select a report from the left to start reading</p>',
        '<p data-i18n="emptySub">Use search or filters to locate themes and types</p>',
        "</div>",
        "</main>",
        "</div>",
        _footer_html(),
        '<button class="totop" id="totop" data-aria-zh="回到顶部" '
        'data-aria-en="Back to top" aria-label="Back to top">↑</button>',
        f"<script>window.HUB_STATS={json.dumps(stats, ensure_ascii=False, sort_keys=True)};</script>",
        f"<script>{_reader_script().replace('__LANG_WRAP__', 'reader-lang-switch')}</script>",
        "</body>\n</html>",
    ]
    return "\n".join(parts)


def build_outputs() -> dict[str, str]:
    topics = collect_topics()
    return {"index.html": render_hub(topics), "reader.html": render_reader(topics)}


GENERATED_TS_RE = re.compile(r'(<p class="muted">最近生成：)[^<]*(</p>)')


def normalize_for_check(text: str) -> str:
    """--check 比对专用归一化：抹平「最近生成」生成时刻时间戳（不参与一致性判定）。

    纯函数，供 tests/ 直接调用。
    """
    return GENERATED_TS_RE.sub(r"\g<1>TIMESTAMP\g<2>", text)


def compare_outputs(outputs: dict[str, str]) -> tuple[list[str], list[str]]:
    """现有汇总页与重算内容比对 -> (stale, missing)。"""
    stale: list[str] = []
    missing: list[str] = []
    for name, content in outputs.items():
        f = ROOT / name
        if not f.exists():
            missing.append(name)
        elif normalize_for_check(f.read_text(encoding="utf-8", errors="replace")) != normalize_for_check(content):
            stale.append(name)
    return stale, missing


def main() -> int:
    ap = argparse.ArgumentParser(description="生成汇总页 index.html / reader.html")
    ap.add_argument("--check", action="store_true", help="校验现有汇总页是否为最新")
    args = ap.parse_args()

    outputs = build_outputs()
    if args.check:
        stale, missing = compare_outputs(outputs)
        if stale:
            print(f"[ERROR] 汇总页已过期：{', '.join(stale)}（运行 python engine/tools/build_hub.py 重新生成）")
            return 1
        if missing:
            print(f"[WARN] 汇总页尚未生成：{', '.join(missing)}（由定时维护首建，不阻断）")
            return 0
        print("汇总页校验通过：index.html / reader.html 均为最新")
        return 0

    try:
        for name, content in outputs.items():
            (ROOT / name).write_text(content, encoding="utf-8")
    except OSError as e:
        print(f"[ERROR] 写入汇总页失败: {e}")
        return 1
    topics = collect_topics()
    n_topics = len(topics)
    n_themes = len(group_by_theme(topics))
    print(f"汇总页已生成：index.html / reader.html（{n_themes} 个主题 · {n_topics} 条业务线）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
