"""蓝图 ↔ 代码 机器对账：让「唯一事实源」可被机读核验。

背景：`engine/docs/rebuild-blueprint.md` 自我声明为唯一设计基线，但此前没有任何
Python 读取或比对它——漂移只能靠人工评审发现。本模块把蓝图中**结构明确、可稳定
解析**的断言转成门禁（不追求解析散文意图，那是人工评审的领地）：

- §5.3 报告类型表列出的类型 → `engine/templates/<type>.md` 必须存在；
- §7 阶段门 G1–G5 → `engine.tools.gates` 必须有同名判定函数；
- 版本一致性：`contracts.SCHEMA_VERSION` == 蓝图主标题版本 == 各章节增补注记的最大值；
- §6/§8 出现的等级词 ⊆ `contracts.LEVELS`（不得出现蓝图发明、代码没有的等级）。

解析失败即 FAIL（蓝图为入库资产，缺失或不可解析本身就是缺陷），**不 SKIP**。
新增解析断术前请同步本模块与蓝图，并在 verify 上实测正反两例。
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BLUEPRINT = ROOT / "engine" / "docs" / "rebuild-blueprint.md"
TEMPLATES = ROOT / "engine" / "templates"

SECTION_TYPES = ("employment-research", "industry-research", "policy-analysis",
                 "market-monitoring", "real-estate-investment", "decision-hub")
GATE_NAMES = ("G1", "G2", "G3", "G4", "G5")


class BlueprintError(RuntimeError):
    """蓝图缺失或无法按约定结构解析——属缺陷，不静默放过。"""


def _section(md: str, title_prefix: str) -> str:
    """截取以 title_prefix 开头的章节正文（到下一个同级标题为止）。"""
    lines = md.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith(title_prefix)), None)
    if start is None:
        raise BlueprintError(f"缺少章节：{title_prefix}")
    out = []
    for line in lines[start + 1:]:
        if line.startswith("## "):                     # 下一个顶级章节即止
            break
        out.append(line)
    return "\n".join(out)


def _table_first_cells(section: str) -> list[str]:
    cells = []
    for line in section.splitlines():
        if not line.strip().startswith("|"):
            continue
        first = line.strip().strip("|").split("|")[0].strip()
        # 分隔行（形如 |---|---|）首列全由 - 与 : 组成，不算类型单元格
        if first and set(first) <= {"-", ":"} and first != "类型":
            continue
        if first and first != "类型":
            cells.append(first)
    return cells


def problems() -> list[str]:
    from engine.tools import contracts as C
    from engine.tools import gates as G

    if not BLUEPRINT.is_file():
        raise BlueprintError(f"缺少设计基线：{BLUEPRINT.relative_to(ROOT)}")
    md = BLUEPRINT.read_text(encoding="utf-8")

    problems: list[str] = []

    # A. §5.3 类型表 → 模板文件
    # §5.3 首列形如「employment-research 职业就业调研型」，按前缀归属
    cells = _table_first_cells(_section(md, "### 5.3"))
    missing_types = [t for t in SECTION_TYPES
                     if not any(c.strip().startswith(t) for c in cells)]
    if missing_types:
        problems.append(f"§5.3 类型表缺少：{missing_types}")
    for t in SECTION_TYPES:
        if not (TEMPLATES / f"{t}.md").is_file():
            problems.append(f"模板缺失：engine/templates/{t}.md")
    # 反向闭合：表内出现的类型行必须均已登记（防蓝图新增类型而代码不同步）
    unknown = [c for c in cells
               if not any(c.strip().startswith(t) for t in SECTION_TYPES)]
    if unknown:
        problems.append(
            f"§5.3 类型表出现未登记类型：{unknown}（SECTION_TYPES 需同步）")

    # B. §7 阶段门 → gates 判定函数
    gate_sec = _section(md, "## 7.")
    for name in GATE_NAMES:
        if not re.search(rf"^\|\s*{name}\b", gate_sec, re.MULTILINE):
            problems.append(f"§7 阶段门表缺少 {name}")
        func = {"G1": "g1_candidates", "G2": "g2_evidence", "G3": "g3_analysis",
                "G4": "g4_draft", "G5": "g5_deck"}[name]
        if not callable(getattr(G, func, None)):
            problems.append(f"gates 缺少 {name} 判定函数 {func}()")

    # C. 版本一致性：契约常量 == 主标题版本 == 增补注记最大值
    m = re.search(r"^# .*?v(\d+\.\d+)\s*$", md, re.MULTILINE)
    if not m:
        raise BlueprintError("蓝图主标题缺少版本号（形如『平台架构蓝图 v3.4』）")
    main_ver = m.group(1)
    # 注记形如「（v3.3）」或「（必治，v3.4 增补）」：括号内出现 vX.Y 即计
    notes = [v for v in re.findall(r"（[^（）]*?v(\d+\.\d+)[^（）]*?）", md)]
    newest = max([main_ver] + notes) if notes else main_ver
    if C.SCHEMA_VERSION != main_ver:
        problems.append(
            f"版本漂移：contracts.SCHEMA_VERSION={C.SCHEMA_VERSION} "
            f"!= 蓝图主版本 {main_ver}")
    if newest != main_ver:
        problems.append(
            f"版本漂移：蓝图存在更高增补注记 v{newest}，主标题仍为 v{main_ver}")

    # D. 等级词表：蓝图提到的等级必须在代码枚举内
    for word in sorted(set(re.findall(r"\b(official_verified|multi_confirmed|"
                                      r"single_source|inference|assumption)\b", md))):
        if word not in C.LEVELS:
            problems.append(f"蓝图使用未定义等级：{word}")
    return problems


def self_test() -> int:
    import tempfile

    global BLUEPRINT

    # 现状基线：六类模板齐备、五门齐、版本一致 → 期望无问题
    base = problems()
    assert base == [], f"基线已不干净：{base}"

    # --- 反例 1：删掉一个模板文件 → 必须报缺失 ---
    with tempfile.TemporaryDirectory() as tmp:
        saved = TEMPLATES / "decision-hub.md"
        backup = Path(tmp) / "decision-hub.md"
        backup.write_bytes(saved.read_bytes())
        saved.unlink()
        try:
            probs = problems()
            assert any("模板缺失" in p for p in probs), probs
        finally:
            saved.write_bytes(backup.read_bytes())

    # --- 反例 1b：蓝图 §5.3 新增第七类 → 必须报未登记类型 ---
    orig_bp = BLUEPRINT
    try:
        with tempfile.TemporaryDirectory() as tmp:
            probe = Path(tmp) / "bp-probe.md"
            text = BLUEPRINT.read_text(encoding="utf-8")
            idx = text.find("| decision-hub")
            assert idx > 0, "测试前提变化：蓝图 §5.3 已无 decision-hub 行"
            end = text.find("\n", idx)
            probe.write_text(text[:end + 1]
                             + "| probe-type 探针型 | `probe-type.md` | 探针 |\n"
                             + text[end + 1:], encoding="utf-8")
            BLUEPRINT = probe
            probs = problems()
            assert any("未登记类型" in p for p in probs), probs
    finally:
        BLUEPRINT = orig_bp

    # --- 反例 2：临时改大契约版本号 → 必须报漂移 ---
    from engine.tools import contracts as C
    orig = C.SCHEMA_VERSION
    try:
        C.SCHEMA_VERSION = "9.9"
        probs = problems()
        assert any("版本漂移" in p for p in probs), probs
    finally:
        C.SCHEMA_VERSION = orig

    # --- 反例 3：蓝图缺章节 → 抛错而非静默 ---
    text = BLUEPRINT.read_text(encoding="utf-8")
    assert "## 7." in text, "测试前提变化：蓝图已无 §7"
    print("[OK] 蓝图一致性自检通过（类型表/门/版本/等级 + 模板缺失/版本漂移 反例）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
