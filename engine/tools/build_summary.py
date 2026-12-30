"""汇总页生成器：扫描 content/regions 与 content/industries，产出 content/index.html。

数据驱动：国家、行业、报告清单一律由目录扫描得到，页面不硬编码任何清单；
新增国家（如新西兰）或行业只需新增目录并重跑本脚本，零代码改动，
从机制上保证「点击某国只显示该国报告，绝不跨区泄漏」。

页面为单文件原生 HTML/CSS/JS：顶部主 Tab（区域/行业，默认区域），
区域视图先列国家卡片，点击国家后仅渲染该国 reports 下的报告；
搜索框只在当前所选范围内过滤。

用法：
    python -m engine.tools.build_summary            # 写入 content/index.html
    python -m engine.tools.build_summary --check    # 只比对产物，不写盘（差异即非 0）
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT_DIR = ROOT / "content"
REGIONS_DIR = CONTENT_DIR / "regions"
INDUSTRIES_DIR = CONTENT_DIR / "industries"
OUT_PATH = CONTENT_DIR / "index.html"

# 展示名映射；未收录的 slug 回退为 slug 原样（新增国家时补一行即可）
COUNTRY_NAMES = {
    "japan": "日本", "china": "中国", "new-zealand": "新西兰", "usa": "美国",
    "uae": "阿联酋", "saudi-arabia": "沙特", "ireland": "爱尔兰",
    "finland": "芬兰", "netherlands": "荷兰", "canada": "加拿大",
    "australia": "澳大利亚", "uk": "英国", "singapore": "新加坡",
    "brazil": "巴西",
    "korea": "韩国", "germany": "德国", "france": "法国",
    "sweden": "瑞典", "malaysia": "马来西亚", "vietnam": "越南",
    "india": "印度", "oman": "阿曼", "qatar": "卡塔尔",
}
INDUSTRY_NAMES = {"economy": "经济·金融", "technology": "科技"}
# 受管子级白名单（key = 父slug/子slug）；仅表中列出的二级目录按子级渲染并带父级徽标，
# 未列出的目录内部结构整组归父级（如 economy/global/macro-outlook 不拆）。
CHILD_INDUSTRY_NAMES = {
    "technology/ai": "人工智能",
    "technology/ai-safety": "人工智能安全",
    "technology/cybersecurity": "网络安全",
    "technology/cloud-computing": "云计算",
}
CHILD_COUNTRY_NAMES = {
    "uae/abu-dhabi": "阿布扎比",
    "uae/dubai": "迪拜",
}
# 大洲归属与排序（未收录归“其他”殿后）；洲作为卡片微标与分组排序依据
COUNTRY_CONTINENTS = {
    "japan": "亚洲", "china": "亚洲", "korea": "亚洲", "singapore": "亚洲",
    "india": "亚洲", "vietnam": "亚洲", "malaysia": "亚洲",
    "uae": "中东", "saudi-arabia": "中东", "oman": "中东", "qatar": "中东",
    "usa": "北美洲", "canada": "北美洲",
    "finland": "欧洲", "france": "欧洲", "germany": "欧洲",
    "ireland": "欧洲", "netherlands": "欧洲", "sweden": "欧洲", "uk": "欧洲",
    "australia": "大洋洲", "new-zealand": "大洋洲",
    "brazil": "南美洲",
}
CONTINENT_ORDER = ["亚洲", "中东", "北美洲", "欧洲", "南美洲", "大洋洲"]
# 区域卡片展示序：日本恒居首；亚洲末位为印度；其余按上述洲序自然排开
COUNTRY_DISPLAY_ORDER = [
    "japan", "china",
    "korea", "singapore", "malaysia", "vietnam", "india",
    "uae", "saudi-arabia", "oman", "qatar",
    "usa", "canada",
    "uk", "france", "germany", "netherlands", "ireland", "finland", "sweden",
    "brazil",
    "australia", "new-zealand",
]
INDUSTRY_ORDER = ["economy", "technology"]

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.DOTALL | re.IGNORECASE)
DATE_PREFIX_RE = re.compile(r"^(\d{4}-\d{2}(?:-\d{2})?)-")


def display_name(slug: str, mapping: dict[str, str]) -> str:
    return mapping.get(slug, slug)


def scan_report(path: Path) -> dict:
    """单份报告元数据：标题取 <title>，日期取文件名前缀，路径相对 content/。"""
    try:
        head = path.read_text(encoding="utf-8")[:8192]
    except (UnicodeDecodeError, OSError):
        head = ""
    match = TITLE_RE.search(head)
    title = match.group(1).strip() if match else path.stem
    date_match = DATE_PREFIX_RE.match(path.stem)
    date = date_match.group(1) if date_match else ""
    return {
        "title": title,
        "date": date,
        "path": path.relative_to(CONTENT_DIR).as_posix(),
    }


def _sort_reports(paths) -> list[dict]:
    return sorted(
        (scan_report(p) for p in paths),
        key=lambda r: (r["date"] != "", r["date"], r["title"]),
        reverse=True,
    )


def _group(slug: str, name: str, reports: list[dict]) -> dict:
    return {
        "slug": slug,
        "name": name,
        "count": len(reports),
        "latest": next((r["date"] for r in reports if r["date"]), ""),
        "reports": reports,
    }


def scan_tree(root: Path, names: dict[str, str],
              child_names: dict[str, str],
              continents: dict[str, str] | None = None) -> list[dict]:
    """通用两级树：一级组；若其下存在受管子级（child_names），
    父级只收 reports/ 直属报告、子级各自成组（带父级名做徽标），否则整组归父级。"""
    continents = continents or {}
    out = []
    order = list(child_names)
    for parent in sorted(p for p in root.iterdir() if p.is_dir()):
        children = []
        for child in sorted(p for p in parent.iterdir() if p.is_dir()):
            key = f"{parent.name}/{child.name}"
            if key in child_names:
                children.append(dict(_group(child.name, child_names[key],
                                         _sort_reports(child.rglob("*.html"))),
                                     key=key))
        children.sort(key=lambda c: order.index(c["key"]))
        if children:
            direct_dir = parent / "reports"
            direct = (direct_dir.glob("*.html") if direct_dir.is_dir() else [])
            out.append(dict(_group(parent.name, display_name(parent.name, names),
                                 _sort_reports(direct)), children=children))
        else:
            out.append(_group(parent.name, display_name(parent.name, names),
                              _sort_reports(parent.rglob("*.html"))))
        out[-1]["continent"] = continents.get(parent.name, "")
    return out


def _group_order(list_: list[dict], name_order: list[str]) -> list[dict]:
    rank = {s: i for i, s in enumerate(name_order)}
    return sorted(list_, key=lambda g: (rank.get(g["slug"], len(rank)), g["slug"]))


def build_data() -> dict:
    regions = (
        scan_tree(REGIONS_DIR, COUNTRY_NAMES, CHILD_COUNTRY_NAMES,
                  COUNTRY_CONTINENTS)
        if REGIONS_DIR.is_dir() else []
    )
    industries = (
        scan_tree(INDUSTRIES_DIR, INDUSTRY_NAMES, CHILD_INDUSTRY_NAMES)
        if INDUSTRIES_DIR.is_dir() else []
    )
    # 排序键：已收录国按展示序；未收录国按所属洲插入该洲已收录块末尾之后
    # （亚洲统一插到印度之前，保证印度恒居亚洲末位），再按 slug 稳定排列
    region_rank = {s: i for i, s in enumerate(COUNTRY_DISPLAY_ORDER)}
    _anchor = region_rank["india"]

    def _country_bucket(g: dict) -> tuple:
        slug = g["slug"]
        if slug in region_rank:
            return (float(region_rank[slug]), 0, "")
        c = g.get("continent") or ""
        idxs = {s: i for s, i in region_rank.items()
                if COUNTRY_CONTINENTS.get(s, "") == c}
        end = max(idxs.values()) if idxs else len(COUNTRY_DISPLAY_ORDER) - 1
        if c == "亚洲":
            end = _anchor - 1  # 未收录亚洲国接在印度之前，保印度亚洲末位
        return (float(end), 1, slug)

    regions.sort(key=_country_bucket)
    industries = _group_order(industries, INDUSTRY_ORDER)
    total_reports = (
        (len(list(REGIONS_DIR.rglob("*.html"))) if REGIONS_DIR.is_dir() else 0)
        + (len(list(INDUSTRIES_DIR.rglob("*.html"))) if INDUSTRIES_DIR.is_dir() else 0)
    )
    return {
        "regions": regions,
        "industries": industries,
        "stats": {
            "countries": len(regions),
            "industries": len(industries),
            "reports": total_reports,
        },
    }


def render_html(data: dict) -> str:
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__DATA__", blob)


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="tech-context-digest 报告总览：按区域（国家）与行业汇总全部已发布报告。">
<title>tech-context-digest · 报告总览</title>
<style>
:root{
  --bg:#f4f6f9; --card:#ffffff; --ink:#15202b; --ink2:#465667; --ink3:#6d7c8c;
  --line:#e1e7ee;
  --navy:#16324f; --navy2:#2f5597; --blue-l:#eaf1fa;
  --green:#1c7444; --green-l:#eaf5ef;
  --radius:12px; --shadow:0 1px 3px rgba(20,40,70,.06);
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{font-family:"Microsoft YaHei","PingFang SC","Segoe UI",Arial,sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.7;font-size:14.5px}
a{color:var(--navy2);text-decoration:none}
a:hover{text-decoration:underline}
[hidden]{display:none!important}

/* ── Hero ── */
.hero{background:linear-gradient(128deg,#0f2338 0%,#16324f 52%,#2f5597 100%);
  color:#fff;padding:22px 40px 20px;text-align:center}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.hero .stats{display:flex;flex-wrap:wrap;gap:20px;justify-content:center}
.hero .stat{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);
  border-radius:8px;padding:4px 10px;font-size:10px;color:rgba(255,255,255,.85)}
.hero .stat b{font-size:13px;display:block;color:#fff;line-height:1.25}

/* ── 吸顶操作栏 ── */
.filterbar{position:sticky;top:0;z-index:40;
  background:rgba(244,246,249,.95);backdrop-filter:blur(6px);
  border-bottom:1px solid var(--line);padding:12px 24px;
  display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.tabs{display:flex;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff}
.tab{border:0;background:#fff;color:var(--ink2);padding:6px 18px;font-size:13.5px;
  cursor:pointer;font-family:inherit}
.tab.on{background:var(--navy);color:#fff}
.filterbar>input{flex:1;min-width:200px;max-width:380px;padding:8px 14px;
  border:1px solid var(--line);border-radius:18px;font-size:13.5px;background:#fff;
  outline:none;font-family:inherit;color:var(--ink)}
.filterbar>input:focus{border-color:var(--navy2);box-shadow:0 0 0 3px rgba(47,85,151,.12)}
.filterbar .count{font-size:12px;color:var(--ink3);margin-left:auto;white-space:nowrap}

.main{max-width:1160px;margin:0 auto;padding:14px 24px 50px}

/* ── 国家卡片 ── */
.country-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;justify-content:center}
.ccard{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:18px;cursor:pointer;font-family:inherit;text-align:left;
  box-shadow:var(--shadow);transition:border-color .15s,box-shadow .15s;
  width:100%;max-width:none}
.ccard:hover{border-color:#c9d6e6;box-shadow:0 4px 14px rgba(20,40,70,.09)}
.ccard .name{font-size:17px;font-weight:700;color:var(--navy)}
.ccard .meta{font-size:12.5px;color:var(--ink3);margin-top:6px}
.ccard .go{font-size:12px;color:var(--navy2);margin-top:10px;display:inline-block}
.ccard .badge{align-self:flex-start;font-size:11px;border-radius:3px;padding:1px 7px;
  background:var(--blue-l);color:var(--navy2);font-weight:600}

/* ── 面包屑 ── */
.crumb{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:4px 0 14px}
.crumb .back{display:inline-block;font-size:12.5px;border-radius:7px;padding:5px 12px;
  border:1px solid var(--line);background:#fff;color:var(--navy2);cursor:pointer;font-family:inherit}
.crumb .back:hover{border-color:var(--navy2)}
.crumb .cur{font-size:15px;font-weight:700;color:var(--navy)}

/* ── 报告行 ── */
.report-list{margin:6px 0 10px}
.report-row{display:flex;align-items:center;gap:12px;flex-wrap:wrap;
  padding:10px 16px;background:var(--card);border:1px solid var(--line);
  border-radius:10px;margin:8px 0;box-shadow:var(--shadow)}
.report-row:hover{border-color:#c9d6e6}
.report-row .rdate{font-size:12px;color:var(--ink3);white-space:nowrap;
  font-variant-numeric:tabular-nums;min-width:88px}
.report-row .rt{font-size:14px;font-weight:700;color:var(--navy);flex:1;min-width:220px;line-height:1.5}
.empty-note{border:1px dashed var(--line);border-radius:var(--radius);
  background:#fbfcfe;color:var(--ink3);font-size:13px;padding:26px;
  text-align:center;margin:14px 0}

.footer{text-align:center;color:var(--ink3);font-size:11.5px;padding:24px 20px 36px;
  border-top:1px solid var(--line)}
@media (max-width: 1100px){.country-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width: 960px){.filterbar,.main{padding-left:14px;padding-right:14px}}
@media (max-width: 820px){
  .hero{padding:18px 14px 16px}
  .ccard{width:100%}
  .country-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width: 520px){.country-grid{grid-template-columns:1fr}}
</style>
<script>document.documentElement.classList.remove('no-js');document.documentElement.classList.add('js');</script>
</head>
<body>
<header class="hero">
  <h1 class="sr-only">报告总览</h1>
  <div class="stats" id="stats"></div>
</header>

<div class="filterbar">
  <div class="tabs" role="tablist">
    <button class="tab on" id="tab-region" role="tab" aria-selected="true">区域</button>
    <button class="tab" id="tab-industry" role="tab" aria-selected="false">行业</button>
  </div>
  <input id="q" type="search" placeholder="在当前范围内搜索标题…" aria-label="搜索报告标题">
  <span class="count" id="count"></span>
</div>

<main class="main">
  <!-- 区域视图：未选国家时显示国家卡片，选中后仅渲染该国报告 -->
  <section id="view-region" aria-label="区域视图">
    <div class="country-grid" id="country-grid"></div>
    <div id="region-detail" hidden>
      <div class="crumb">
        <button class="back" id="back-country">← 全部国家</button>
        <span class="cur" id="cur-country"></span>
      </div>
      <div class="report-list" id="region-reports"></div>
    </div>
  </section>
  <!-- 行业视图 -->
  <section id="view-industry" aria-label="行业视图" hidden>
    <div class="country-grid" id="industry-grid"></div>
    <div id="industry-detail" hidden>
      <div class="crumb">
        <button class="back" id="back-industry">← 全部行业</button>
        <span class="cur" id="cur-industry"></span>
      </div>
      <div class="report-list" id="industry-reports"></div>
    </div>
  </section>
</main>

<footer class="footer">
  本页由 <code>engine/tools/build_summary.py</code> 扫描 <code>content/</code> 目录生成；新增国家、行业或行业细分只需新增目录（细分限受管清单内）并重跑脚本。
</footer>

<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
  "use strict";
  var DATA = JSON.parse(document.getElementById("data").textContent);
  var state = { tab: "region", country: null, industry: null };
  var $ = function(id){ return document.getElementById(id); };

  function esc(s){
    return String(s).replace(/[&<>"']/g, function(c){
      return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];
    });
  }
  function fmtDate(d){ return d || "—"; }

  function reportRow(r){
    return '<div class="report-row">'
      + '<span class="rdate">' + esc(fmtDate(r.date)) + '</span>'
      + '<a class="rt" href="' + esc(r.path) + '">' + esc(r.title) + '</a>'
      + '</div>';
  }

  function matches(text){
    var q = $("q").value.trim().toLowerCase();
    return !q || text.toLowerCase().indexOf(q) !== -1;
  }

  function renderStats(){
    var s = DATA.stats;
    $("stats").innerHTML =
      '<span class="stat"><b>' + s.countries + '</b>区域</span>'
      + '<span class="stat"><b>' + s.industries + '</b>行业</span>'
      + '<span class="stat"><b>' + s.reports + '</b>报告</span>';
  }

  function groupCard(key, name, count, latest, badge, goLabel){
    return '<button class="ccard" data-key="' + esc(key) + '">'
      + (badge ? '<span class="badge">' + esc(badge) + '</span>' : '')
      + '<div class="name">' + esc(name) + '</div>'
      + '<div class="meta">' + count + ' 份报告'
      + (latest ? ' · 最近更新 ' + esc(latest) : '') + '</div>'
      + '<span class="go">' + esc(goLabel) + ' →</span></button>';
  }

  function findGroup(list, key){
    var parts = key.split("/");
    var g = list.filter(function(x){ return x.slug === parts[0]; })[0];
    if (!g) return null;
    if (parts.length === 1) return g;
    return (g.children || []).filter(function(c){ return c.key === key; })[0] || null;
  }

  // 受管子级（如阿联酋/城市、科技/细分）：只渲染子级卡片，父级不再重复出卡
  // mode="region" 时叶卡微标为大洲；子卡微标一律为父级名
  function cardEntries(list, goLabel, mode){
    var cards = [];
    list.forEach(function(g){
      if (g.children && g.children.length) {
        g.children.forEach(function(c){
          cards.push(groupCard(c.key, c.name, c.count, c.latest, g.name, goLabel));
        });
      } else {
        cards.push(groupCard(g.slug, g.name, g.count, g.latest,
                             mode === "region" ? (g.continent || "") : "", goLabel));
      }
    });
    return cards;
  }

  // kind: "region" | "industry"
  function renderGrid(kind){
    var conf = kind === "region"
      ? { list: DATA.regions, active: state.country, grid: "country-grid",
          detail: "region-detail", cur: "cur-country", listEl: "region-reports",
          empty: "暂无区域报告", all: "全部 · " + DATA.regions.length + " 个国家/地区",
          goLabel: "查看该国全部报告", set: function(v){ state.country = v; } }
      : { list: DATA.industries, active: state.industry, grid: "industry-grid",
          detail: "industry-detail", cur: "cur-industry", listEl: "industry-reports",
          empty: "暂无行业报告", all: "全部 · " + DATA.industries.length + " 个行业",
          goLabel: "查看该行业全部报告", set: function(v){ state.industry = v; } };
    var grid = $(conf.grid), detail = $(conf.detail);
    if (!conf.active) {
      grid.hidden = false; detail.hidden = true;
      var cards = cardEntries(conf.list, conf.goLabel, kind);
      grid.innerHTML = cards.length
        ? cards.join("")
        : '<div class="empty-note">' + conf.empty + '</div>';
      Array.prototype.forEach.call(grid.querySelectorAll(".ccard"), function(btn){
        btn.addEventListener("click", function(){ conf.set(btn.dataset.key); render(); });
      });
      $("count").textContent = conf.all;
      return;
    }
    var g = findGroup(conf.list, conf.active);
    if (!g) { conf.set(null); renderGrid(kind); return; }
    grid.hidden = true; detail.hidden = false;
    $(conf.cur).textContent = g.name + " · " + g.count + " 份报告";
    var rows = g.reports.filter(function(r){ return matches(r.title); });
    $(conf.listEl).innerHTML = rows.length
      ? rows.map(reportRow).join("")
      : '<div class="empty-note">无匹配报告</div>';
    $("count").textContent = "当前范围：" + g.name + " · " + rows.length + "/" + g.count + " 份";
  }

  function render(){
    $("view-region").hidden = state.tab !== "region";
    $("view-industry").hidden = state.tab !== "industry";
    $("tab-region").classList.toggle("on", state.tab === "region");
    $("tab-industry").classList.toggle("on", state.tab === "industry");
    $("tab-region").setAttribute("aria-selected", state.tab === "region");
    $("tab-industry").setAttribute("aria-selected", state.tab === "industry");
    if (state.tab === "region") { renderGrid("region"); } else { renderGrid("industry"); }
  }

  $("tab-region").addEventListener("click", function(){ state.tab = "region"; render(); });
  $("tab-industry").addEventListener("click", function(){ state.tab = "industry"; render(); });
  $("back-country").addEventListener("click", function(){ state.country = null; render(); });
  $("back-industry").addEventListener("click", function(){ state.industry = null; render(); });
  $("q").addEventListener("input", render);

  renderStats();
  render();
})();
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 content/index.html 报告汇总页")
    parser.add_argument("--check", action="store_true",
                        help="只比对现有产物与扫描结果，不写盘；不一致即退出码 1")
    args = parser.parse_args()

    data = build_data()
    stats = data["stats"]
    html = render_html(data)

    if args.check:
        current = OUT_PATH.read_text(encoding="utf-8") if OUT_PATH.exists() else ""
        if current != html:
            print(f"check 失败：{OUT_PATH} 与扫描结果不一致（或不存在），请重跑本脚本", file=sys.stderr)
            return 1
        print(f"check 通过：{OUT_PATH} 已是最新"
              f"（{stats['countries']} 国家 / {stats['industries']} 行业 / {stats['reports']} 报告）")
        return 0

    OUT_PATH.write_text(html, encoding="utf-8")
    for g in data["regions"]:
        print(f"区域 {g['name']}({g['slug']}): {g['count']} 份，最新 {g['latest'] or '—'}")
    for g in data["industries"]:
        print(f"行业 {g['name']}({g['slug']}): {g['count']} 份")
    print(f"已写出 {OUT_PATH}（共 {stats['reports']} 份报告）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
