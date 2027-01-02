"""来源政策：允许与禁用的唯一裁决入口。

依据 engine/docs/rebuild-blueprint.md §11。历史冲突域名在
``source_policy.json::conflicts_resolved`` 逐个裁定；主题级真实来源白名单在
``themes/<theme>/profile.json::sources.whitelist`` 按 priority 排序维护。

匹配规则：完整注册域精确匹配，或其子域显式继承（``data.imf.org``
命中 ``imf.org``）；不做「末两段」归一，避免整段公共后缀被放行。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POLICY_PATH = Path(__file__).with_name("source_policy.json")
THEMES_DIR = ROOT / "themes"
PROCESSED_DIR = ROOT / "data" / "processed"


def load_policy(path: Path = POLICY_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _norm(host: str) -> str:
    return (host or "").strip().lower().removeprefix("www.")


def _matches(domain: str, pattern: str) -> bool:
    """pattern 为注册域：允许其本身与其子域。"""
    d, p = _norm(domain), _norm(pattern)
    return bool(d) and bool(p) and (d == p or d.endswith("." + p))


def load_profile(theme: str, themes_dir: Path | None = None) -> dict:
    """读取主题 profile；缺失返回空字典，由调用方回退到全局政策。"""
    base = Path(themes_dir) if themes_dir else THEMES_DIR
    path = base / theme / "profile.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def theme_whitelist(theme: str, themes_dir: Path | None = None) -> list[dict]:
    """主题真实来源白名单，按 priority 升序（越小越优先）。"""
    entries = load_profile(theme, themes_dir).get("sources", {}).get("whitelist", [])
    valid = [e for e in entries
             if isinstance(e, dict) and str(e.get("domain", "")).strip()]
    return sorted(valid, key=lambda e: (int(e.get("priority", 999)),
                                        _norm(str(e["domain"]))))


def theme_lookup(theme: str, domain: str, themes_dir: Path | None = None) -> dict | None:
    """在白名单中按注册域查找条目（含子域继承），未命中返回 None。"""
    for entry in theme_whitelist(theme, themes_dir):
        if _matches(domain, entry["domain"]):
            return entry
    return None


def _result(allowed: bool, reason: str, **meta) -> dict:
    return {"allowed": allowed, "reason": reason, "kind": meta.get("kind", ""),
            "org_name": meta.get("org_name", ""), "type": meta.get("type", ""),
            "tier": meta.get("tier", ""), "lang": meta.get("lang", ""),
            "priority": meta.get("priority")}


def resolve_domain(domain: str, theme: str = "",
                   policy: dict | None = None) -> dict:
    """解析域名合规性与来源元数据，供门禁与采集器共用同一套裁决。"""
    policy = policy or load_policy()

    for item in policy.get("conflicts_resolved", []):
        if _matches(domain, item["domain"]):
            verdict = item["verdict"]
            return _result(verdict != "blocked",
                           f"冲突域名裁定（{verdict}）：{item['reason']}",
                           kind="conflict")

    if any(_matches(domain, item) for item in policy.get("blocked_domains", [])):
        return _result(False, "命中禁用名单", kind="blocked")

    if any(_matches(domain, item) for item in policy.get("allowed_domains", [])):
        return _result(True, "全局白名单命中（含子域）", kind="global")

    entry = theme_lookup(theme, domain) if theme else None
    if entry:
        return _result(
            True,
            f"主题白名单命中（type={entry.get('type', '?')}, "
            f"priority={entry.get('priority', '?')}）",
            kind="theme", org_name=str(entry.get("org_name", "")),
            type=str(entry.get("type", "")), tier=str(entry.get("tier", "")),
            lang=str(entry.get("lang", "")), priority=entry.get("priority"))

    return _result(False, "未登记域名，须走申请—裁定—留痕流程", kind="")


def check_domain(domain: str, policy: dict | None = None,
                 theme: str = "") -> tuple[bool, str]:
    """返回 (是否允许入库, 原因)。豁免需留痕，不在本函数静默放行。"""
    outcome = resolve_domain(domain, theme=theme, policy=policy)
    return outcome["allowed"], outcome["reason"]


def check_items(items: list[dict], policy: dict | None = None,
                theme: str = "") -> list[str]:
    problems = []
    for item in items:
        ok, why = check_domain(item.get("domain", ""), policy, theme)
        if not ok:
            problems.append(f"{item.get('item_id', '?')}: {why}")
    return problems


ALLOWED_VERDICTS = {"blocked", "lead_only", "allow_official_only"}


def conflict_policy_problems(policy_doc: dict) -> list[str]:
    """裁定表自身合法性：缺 domain / verdict 非法 / 缺理由 均拦（防静默放宽）。"""
    problems = []
    for item in policy_doc.get("conflicts_resolved", []):
        if not isinstance(item, dict):
            problems.append(f"conflicts_resolved 条目不是对象：{item!r}")
            continue
        dom = str(item.get("domain", "")).strip()
        verdict = str(item.get("verdict", ""))
        if not dom:
            problems.append(f"conflicts_resolved 缺 domain：{item!r}")
        if verdict not in ALLOWED_VERDICTS:
            problems.append(f"conflicts_resolved verdict 非法：{verdict!r}")
        if not str(item.get("reason", "")).strip():
            problems.append(f"conflicts_resolved 缺 reason：{dom or '(无名)'}")
    return problems


def check_themes(themes_dir: Path | None = None) -> list[str]:
    """遍历全部主题，要求其白名单可被同一套来源政策解析（新增主题即被覆盖）。"""
    base = Path(themes_dir) if themes_dir else THEMES_DIR
    problems: list[str] = []
    for path in sorted(base.glob("*/profile.json")):
        theme = path.parent.name
        data = json.loads(path.read_text(encoding="utf-8"))
        entries = data.get("sources", {}).get("whitelist", [])
        if not entries:
            problems.append(f"{theme}: 白名单为空")
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                problems.append(f"{theme}: 白名单条目不是对象：{entry!r}")
                continue
            domain = str(entry.get("domain", "")).strip()
            if not domain:
                problems.append(f"{theme}: 存在无域名的白名单条目")
                continue
            ok, why = check_domain(domain, theme=theme)
            if not ok:
                problems.append(f"{theme}: {domain} 无法解析（{why}）")
            if _norm(domain).endswith(".cn"):
                problems.append(f"{theme}: 白名单含 .cn 站点 {domain}")
            priority = entry.get("priority")
            if priority is not None and not isinstance(priority, int):
                problems.append(f"{theme}: priority 非法 {priority!r}")
    # 裁定表本身也须合法（新增/修改裁定若缺理由或 verdict 非法即拦）
    problems.extend(conflict_policy_problems(load_policy()))
    return problems


def _registry_selftest(tmp: Path) -> None:
    """登记 tier 门禁反例：一致放行、越级拦截、未登记域拦截。"""
    base = tmp / "processed"
    theme_dir = tmp / "themes" / "demo"
    theme_dir.mkdir(parents=True)
    (theme_dir / "profile.json").write_text(json.dumps(
        {"sources": {"whitelist": [
            {"domain": "gov.go.jp", "type": "official", "tier": "official", "priority": 1},
            {"domain": "corp.co.jp", "type": "enterprise", "tier": "enterprise",
             "priority": 2}]}}), encoding="utf-8")
    reg = base / "demo" / "2026-12"
    reg.mkdir(parents=True)
    (reg / "source_registry.json").write_text(json.dumps(
        {"sources": [
            {"domain": "gov.go.jp", "tier": "official"},
            {"domain": "corp.co.jp", "tier": "official"},      # 越级
            {"domain": "wild.example", "tier": "official"}]}, ensure_ascii=False),
        encoding="utf-8")
    tdir = tmp / "themes"
    problems = registry_tier_problems(base, themes_dir=tdir)
    assert any("corp.co.jp" in p and "enterprise" in p for p in problems), problems
    assert any("wild.example" in p for p in problems), problems
    assert sum("gov.go.jp" in p for p in problems) == 0, problems
    # 订正后应全绿
    (reg / "source_registry.json").write_text(json.dumps(
        {"sources": [
            {"domain": "gov.go.jp", "tier": "official"},
            {"domain": "corp.co.jp", "tier": "enterprise"}]},
        ensure_ascii=False), encoding="utf-8")
    assert registry_tier_problems(base, themes_dir=tdir) == [], \
        registry_tier_problems(base, themes_dir=tdir)


def iter_registries(base: Path | None = None):
    """遍历采集登记（data/processed/**/source_registry.json），产出 (theme, path)。"""
    root = Path(base) if base else PROCESSED_DIR
    if not root.is_dir():
        return
    for path in sorted(root.rglob("source_registry.json")):
        rel = path.relative_to(root)
        yield (rel.parts[0] if len(rel.parts) > 1 else ""), path


def registry_source_count(base: Path | None = None) -> int:
    total = 0
    for _theme, path in iter_registries(base):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        total += len(data.get("sources", []) or [])
    return total


def registry_tier_problems(base: Path | None = None,
                           themes_dir: Path | None = None) -> list[str]:
    """登记源 tier 自报一致性：registry.tier 须等于该域在主题白名单中的 tier。

    背景：registry 是来源域的登记口径（blueprint §5.2），但其 tier 长期无机器判据，
    存在自报越级（如 enterprise/industry 域记 official）；且独立性 F2 曾直接以
    registry 为白名单源，形成「自己登记即放行」的循环。本函数只检测不修改，
    数据订正另行裁定。
    """
    problems: list[str] = []
    for theme, path in iter_registries(base):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            problems.append(f"{path}: 无法解析（{exc}）")
            continue
        whitelist = {e["domain"]: e
                      for e in theme_whitelist(theme, themes_dir=themes_dir)} if theme else {}
        for entry in data.get("sources", []) or []:
            if not isinstance(entry, dict):
                problems.append(f"{path}: 条目不是对象：{entry!r}")
                continue
            domain = str(entry.get("domain", "")).strip()
            tier = str(entry.get("tier", "")).strip()
            if not domain:
                problems.append(f"{path}: 条目缺 domain：{entry!r}")
                continue
            want = whitelist.get(domain)
            if want is None:
                problems.append(f"{path}: {domain} 未登记于主题白名单（theme={theme or '?'}）")
                continue
            expect = str(want.get("tier") or want.get("type") or "").strip()
            if tier and expect and tier != expect:
                problems.append(
                    f"{path}: {domain} tier={tier} 与白名单 {expect} 不一致")
    return problems


def self_test() -> int:
    import tempfile
    policy = load_policy()
    assert check_domain("imf.org", policy)[0]
    assert check_domain("data.imf.org", policy)[0], "官方子域应继承白名单"
    assert not check_domain("data.stats.gov.cn", policy)[0], \
        "已从全局清单移除的中文官方域不得再放行"
    assert not check_domain("evil.gov.cn", policy)[0], "整段 gov.cn 不应被放行"
    assert not check_domain("example-gossip.com", policy)[0]
    assert not check_domain("unknown-site.example", policy)[0]
    ok, why = check_domain("mp.weixin.qq.com", policy)
    assert ok and "lead_only" in why

    # 主题白名单：命中、优先级、子域继承
    wl = theme_whitelist("economy")
    assert wl, "economy 白名单不得为空"
    assert [e["domain"] for e in wl][:2] == ["imf.org", "worldbank.org"], \
        "白名单应按 priority 升序"
    assert all(not _norm(e["domain"]).endswith(".cn") for e in wl), \
        "主题白名单不得含 .cn 站点"
    assert all(e.get("lang") == "en" for e in wl), "白名单只收英文源"

    ok, why = check_domain("reuters.com", policy, theme="economy")
    assert ok and "priority=101" in why, why
    assert theme_lookup("economy", "www.reuters.com")["domain"] == "reuters.com"
    assert check_domain("reuters.com", policy)[0] is False, \
        "未进全局且未指定主题时不得放行"
    assert theme_lookup("economy", "unknown-site.example") is None
    assert theme_whitelist("no-such-theme") == []

    assert check_items([{"item_id": "i-1", "domain": "bea.gov"}], theme="economy") == []

    # 全主题白名单均可被同一套政策解析
    assert check_themes() == [], check_themes()
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "demo" / "profile.json"
        bad.parent.mkdir(parents=True)
        bad.write_text(json.dumps({"sources": {"whitelist": [
            {"domain": "ok.org", "type": "official", "priority": 1},
            {"domain": "bad.cn", "type": "media", "priority": "x"}]}}),
            encoding="utf-8")
        problems = check_themes(Path(tmp))
        assert any("bad.cn" in p for p in problems), problems
        assert any("priority" in p for p in problems), problems

    # 裁定表合法性：verdict/domain/reason 缺失必须被拦
    bad_policy = {"conflicts_resolved": [
        {"domain": "", "verdict": "maybe", "reason": ""},
        {"domain": "ok.org", "verdict": "lead_only", "reason": "转载"}]}
    bad_probs = conflict_policy_problems(bad_policy)
    assert any("verdict" in p for p in bad_probs), bad_probs
    assert any("domain" in p for p in bad_probs), bad_probs
    assert conflict_policy_problems(load_policy()) == []
    with tempfile.TemporaryDirectory() as tmp:
        _registry_selftest(Path(tmp))
    print("[OK] 来源政策自检通过（含登记 tier 门禁反例）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
