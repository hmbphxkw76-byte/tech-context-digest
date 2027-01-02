"""报告骨架的机器校验：让 themes/<theme>/report_structures.yaml 成为真正的机器输入。

背景：蓝图 §5.3/§6.1 要求「C6.sections 的节序与必选节与注册表逐字一致」，但该
yaml 此前无任何 Python 消费者（实证漂移见 governance-review-2027-01-01-bi-zhi-2.md）。
本模块把声明式骨架接入判定：

- ``load_structure(theme)``  解析主题骨架注册表（零依赖 YAML 子集解析）。
- ``resolve_variants(structure, hint)``  按 run 标识（run_id / scope 关键词）定位变体。
- ``problems(titles, structure, hint)``  逐字比对节序；返回差异清单（空 = 合规）。

约定（为什么允许「任一变体」兜底）：注册表按 ``themes`` 列表把子主题挂到变体；
当 hint 无法唯一命中时，退化为「与任一变体内逐字一致即通过」，同时把歧义写入
返回的 ``ambiguous`` 提示——宁可放宽归属、不放过节序/字面的任何漂移。

YAML 子集：仅支持缩进映射/列表、行内 ``[a, b]``、整行注释与引号标量；
遇到不支持的结构直接抛 ``ValueError``（不静默解析错）。
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
THEMES_DIR = ROOT / "themes"

# 蓝图 §5.3 跨主题必选节（顺序固定）：注册表未声明 common_required_sections 时回退本默认，
# 避免「不声明即免检」的口径漏洞。
DEFAULT_COMMON = ("置信度标注", "信息差与未核验清单", "自动验证结果")


class StructureError(ValueError):
    """骨架注册表不可解析或与预期结构不符。"""


def _strip_comment(line: str) -> str:
    out, in_quote = [], None
    for ch in line:
        if in_quote:
            out.append(ch)
            if ch == in_quote:
                in_quote = None
            continue
        if ch in "'\"":
            in_quote = ch
            out.append(ch)
            continue
        if ch == "#":
            break
        out.append(ch)
    return "".join(out).rstrip()


def _scalar(text: str):
    text = text.strip()
    if not text:
        return None
    if text.startswith("[") and text.endswith("]"):
        inner = text[1:-1].strip()
        return [_scalar(p) for p in inner.split(",")] if inner else []
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "'\"":
        return text[1:-1]
    return text


def _parse_block(lines: list[tuple[int, str]], start: int, indent: int):
    """解析从 start 起、缩进恰为 indent 的块；返回 (值, 下一行号)。"""
    if start >= len(lines):
        return None, start
    if lines[start][1].startswith("- "):                      # 列表
        items = []
        i = start
        while i < len(lines) and lines[i][0] == indent and lines[i][1].startswith("- "):
            inline = lines[i][1][2:].strip()
            if ":" in inline and not inline.startswith("["):   # 列表项是映射的开头
                first_key, _, rest = inline.partition(":")
                item: dict = {first_key.strip(): _scalar(rest)}
                i += 1
                while i < len(lines) and lines[i][0] > indent:
                    k, v = _split_kv(lines[i][1])
                    if v is None:                              # 嵌套块
                        val, i = _parse_block(lines, i + 1, lines[i + 1][0] if i + 1 < len(lines)
                                              else indent)
                        item[k] = val
                    else:
                        item[k] = v
                        i += 1
                items.append(item)
            else:
                items.append(_scalar(inline))
                i += 1
        return items, i
    # 映射
    mapping: dict = {}
    i = start
    while i < len(lines) and lines[i][0] == indent and not lines[i][1].startswith("- "):
        key, value = _split_kv(lines[i][1])
        if value is None:
            nxt = i + 1
            if nxt < len(lines) and lines[nxt][0] > indent:
                val, i = _parse_block(lines, nxt, lines[nxt][0])
                mapping[key] = val
            else:
                mapping[key] = None
                i = nxt
        else:
            mapping[key] = value
            i += 1
    return mapping, i


def _split_kv(text: str) -> tuple[str, object]:
    if ":" not in text:
        raise StructureError(f"不是键值行：{text!r}")
    key, _, rest = text.partition(":")
    rest = rest.strip()
    return key.strip(), (_scalar(rest) if rest else None)


def parse(text: str) -> dict:
    raw_lines: list[tuple[int, str]] = []
    buf_text = None
    buf_indent = 0
    for raw in text.splitlines():
        stripped = _strip_comment(raw.replace("\t", "  ")).rstrip()
        if buf_text is not None:                  # 续接跨行的行内列表
            buf_text = f"{buf_text} {stripped.strip()}"
            if "]" in stripped:
                raw_lines.append((buf_indent, buf_text))
                buf_text = None
            continue
        if not stripped.strip():
            continue
        if "[" in stripped and "]" not in stripped:   # 行内列表跨行开始
            buf_indent = len(stripped) - len(stripped.lstrip(" "))
            buf_text = stripped.strip()
            continue
        raw_lines.append((len(stripped) - len(stripped.lstrip(" ")), stripped.strip()))
    if buf_text is not None:
        raise StructureError(f"行内列表未闭合：{buf_text!r}")
    lines = [(ind, text) for ind, text in raw_lines if text.strip()]
    if not lines:
        raise StructureError("空文件")
    value, idx = _parse_block(lines, 0, lines[0][0])
    if idx != len(lines):
        raise StructureError(f"解析未消费全部内容（停在第 {idx+1} 行）")
    if not isinstance(value, dict):
        raise StructureError("顶层须为映射")
    return value


def registry_problems(structure: dict) -> list[str]:
    """注册表自身合宪性：每个变体骨架必须含其必选节（变体级声明优先，否则主题级 common）。"""
    common = [str(x) for x in (structure.get("common_required_sections") or [])]
    problems = []
    for v in structure["variants"]:
        need = ([str(x) for x in (v.get("required_sections") or [])] or list(common))
        sk = [str(x) for x in v["skeleton"]]
        # 子串匹配：允许节名带编号或主题化前缀（如「九、参考来源清单」）
        missing = [c for c in need if not any(c in s for s in sk)]
        if missing:
            problems.append(f"[{v['usage']}] 缺必选节 {missing}")
    return problems


def load_structure(theme: str) -> dict:
    path = THEMES_DIR / theme / "report_structures.yaml"
    if not path.is_file():
        raise StructureError(f"缺少骨架注册表：{path.relative_to(ROOT)}")
    doc = parse(path.read_text(encoding="utf-8"))
    variants = []
    for t in doc.get("types") or []:
        for v in t.get("variants") or []:
            variants.append({
                "type_id": str(t.get("id", "")),
                "usage": str(v.get("usage", "")),
                "themes": [str(x) for x in (v.get("themes") or [])],
                "skeleton": [str(x) for x in (v.get("skeleton") or [])],
                # 类型专属必选节可覆盖主题级默认（如 decision-hub 以「暴露的缺失清单」
                # 承担信息差职能，并用「参考来源清单」替代之）；未声明则回退顶层 common。
                "required_sections": [str(x) for x in (v.get("required_sections") or [])],
            })
    common = ([str(x) for x in (doc.get("common_required_sections") or [])]
              or list(DEFAULT_COMMON))
    if not variants:
        raise StructureError(f"{path.relative_to(ROOT)} 未解析出任何变体骨架")
    structure = {"common_required_sections": common, "variants": variants}
    bad = registry_problems(structure)
    if bad:
        raise StructureError(
            f"{path.relative_to(ROOT)} 注册表自身不合规（缺跨主题必选节）：" + "；".join(bad))
    return structure


def resolve_variants(structure: dict, hint: str = "") -> tuple[list[dict], bool]:
    """返回 (候选变体, 是否有唯一命中)。hint 命中 themes 列表则收敛到该变体。"""
    keys = [k.strip() for k in str(hint).replace("/", " ").replace("_", "-").split()]
    hit = [v for v in structure["variants"]
           if any(k in v["themes"] for k in keys if k)]
    return (hit, True) if hit else (list(structure["variants"]), False)


def problems(titles: list[str], structure: dict, hint: str = "") -> list[str]:
    """逐字比对 C6 节标题序列与注册表骨架；返回差异清单。"""
    titles = [str(t) for t in titles]
    candidates, unique = resolve_variants(structure, hint)
    exact = [v for v in candidates if v["skeleton"] == titles]
    if exact:
        return []
    detail = []
    for v in candidates[:3]:
        want = v["skeleton"]
        if len(want) != len(titles):
            detail.append(f"[{v['usage']}] 节数 {len(titles)} != {len(want)}")
            continue
        diff = [(i + 1, got, exp) for i, (got, exp) in enumerate(zip(titles, want))
                if got != exp]
        detail.append(f"[{v['usage']}] 前几处差异：{diff[:3]}")
    prefix = "" if unique else "（hint 未唯一命中，按全部变体比对）"
    return [f"骨架与注册表不一致{prefix}：" + "；".join(detail)]


def self_test() -> int:
    import tempfile

    # --- 正例：真实注册表 + 逐字一致的节序列 ---
    struct = load_structure("japan")
    assert struct["common_required_sections"], struct
    var = struct["variants"][0]
    assert problems(list(var["skeleton"]), struct, "career-driver") == []

    # --- 反例 1：错字必须被拦（实证过的漂移形态「値不值」类） ---
    bad = list(var["skeleton"])
    bad[0] = bad[0].replace("核心结论", "核结论")
    probs = problems(bad, struct, "career-driver")
    assert probs and "骨架与注册表不一致" in probs[0], probs

    # --- 反例 2：删节/乱序/增节均被拦 ---
    assert problems(list(reversed(var["skeleton"])), struct, "career-driver")
    assert problems(list(var["skeleton"])[:-1], struct, "career-driver")
    assert problems(list(var["skeleton"]) + ["额外一节"], struct, "career-driver")

    # --- 反例 3：hint 未命中时按全部变体比对，仍不允许任何漂移 ---
    assert problems(bad, struct, "no-such-theme")
    # 但另一变体的合法骨架在 hint 未命中时应通过（宁可放宽归属、不放漂移）
    other = next(v for v in struct["variants"] if v["skeleton"] != var["skeleton"])
    assert problems(list(other["skeleton"]), struct, "no-such-theme") == []

    # --- 反例 4：解析器对不支持结构必须报错，不静默出错 ---
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "x.yaml"
        p.write_text("a: |\n  多行文本\n", encoding="utf-8")
        try:
            parse(p.read_text(encoding="utf-8"))
        except StructureError:
            pass
        else:
            raise AssertionError("block scalar 未被拒绝")
        p.write_text("- a\n  - b\n", encoding="utf-8")
        try:
            parse(p.read_text(encoding="utf-8"))
        except StructureError:
            pass
        else:
            raise AssertionError("非法规格未拒绝")

    # --- 反例 5：缺注册表必须显式报错 ---
    try:
        load_structure("__missing_theme__")
    except StructureError:
        pass
    else:
        raise AssertionError("缺注册表未报错")

    # --- 反例 6：注册表自身缺跨主题必选节必须被拦（不声明≠免检，回退默认三节） ---
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "x.yaml"
        p.write_text("types:\n  - id: t\n    variants:\n      - usage: v\n"
                     "        themes: [k]\n        skeleton: [一、核心结论, 决策件]\n",
                     encoding="utf-8")
        st = parse(p.read_text(encoding="utf-8"))
        probs = registry_problems({"common_required_sections": list(DEFAULT_COMMON),
                                    "variants": st["types"][0]["variants"]})
        assert any("必选节" in x for x in probs), probs

    # 现网三个主题的注册表均须含必选三节（economy/technology 已补齐）
    for theme in ("japan", "economy", "technology"):
        assert load_structure(theme)["common_required_sections"], theme
        assert registry_problems(load_structure(theme)) == [], theme

    print("[OK] 骨架校验自检通过（正例/错字/删节/乱序/hint 未命中/解析拒绝/缺表/必选节 8 组）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
