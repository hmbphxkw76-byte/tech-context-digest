"""采集路由：来源域 → 合规裁决 + 核验动作清单。

目的：把「什么来源配什么核验动作」从散文纪律变成可执行表，供 collector / verifier
单元与 `.planning/skills/tcd-dispatch/` 路由共用。合规裁决一律走
``policy.resolve_domain``（唯一事实源），本模块只做动作映射与上限推导，不复制判定。

- ``match(domain, theme)``：一次拿到允许性、机构、type/tier、优先级、必做动作与可支撑上限；
- ``plan_collection(theme)``：按 priority 升序输出整个白名单的采集工单；
- 上限与 ``contracts.recompute_level`` 对齐：official/organization 可达 official_verified
  （仍需快照哈希 + anchor + locator），media 封顶 multi_confirmed，其余封顶 single_source。
"""
from __future__ import annotations

from engine.tools import policy as P

# type/tier → 必做核验动作（采集与核验单元共用同一份清单）
ACTIONS: dict[str, list[str]] = {
    "official": [
        "快照留痕：抓取存 data/raw/<theme>/<维度段>/，记 URL/域名/type/tier/lang/priority/fetched_at",
        "official_verified 需 archive_hash 命中快照索引，并带 anchor 与 locator",
        "时效：标 valid_from / valid_to，过期即降级拦截",
    ],
    "organization": [
        "按官方一手对待：快照 + archive_hash + anchor + locator 齐全",
        "核对为一手页面，非转载、非聚合；转引数值一律降级 single_source",
    ],
    "media": [
        "只作线索与交叉核对，引用须标「需核实原文」",
        "不得单独支撑 official_verified；多源一致时按独立性三判升级 multi_confirmed",
    ],
    "industry": [
        "仅行情/趋势线索，封顶 single_source，禁止进入事实型结论",
    ],
    "platform": [
        "仅样本线索，封顶 single_source；样本立档须可回溯到具体页面",
    ],
    "enterprise": [
        "企业自述仅作他方反应线索，封顶 single_source，不得当作独立事实",
    ],
}

# 来源类型可支撑的信息等级上限（与 contracts.recompute_level 一致）
CEILING: dict[str, str] = {
    "official": "official_verified",
    "organization": "official_verified",
    "media": "multi_confirmed",
    "industry": "single_source",
    "platform": "single_source",
    "enterprise": "single_source",
}

_UNKNOWN_ACTIONS = [
    "未登记域名：走「申请—裁定—留痕」，禁止入库；不得静默放行",
]


def required_actions(match: dict) -> list[str]:
    """按来源类型给出必做动作；未知类型按最严处理。"""
    kind = str(match.get("type") or match.get("kind") or "")
    return list(ACTIONS.get(kind, _UNKNOWN_ACTIONS))


def ceiling(match: dict) -> str:
    """来源可支撑的等级上限；被禁用或未登记返回 blocked。"""
    if not match.get("allowed"):
        return "blocked"
    kind = str(match.get("type") or "")
    return CEILING.get(kind, "single_source")


def match(domain: str, theme: str = "") -> dict:
    """解析单个域名：政策裁决 + 必做动作 + 上限。"""
    out = P.resolve_domain(domain, theme=theme)
    out["actions"] = required_actions(out)
    out["ceiling"] = ceiling(out)
    return out


def plan_collection(theme: str) -> list[dict]:
    """按 priority 升序输出主题白名单采集工单（含上限与动作）。"""
    plan = []
    for entry in P.theme_whitelist(theme):
        item = {k: entry.get(k) for k in
                ("domain", "org_name", "type", "tier", "lang", "priority")}
        item["ceiling"] = CEILING.get(str(entry.get("type")), "single_source")
        item["actions"] = list(ACTIONS.get(str(entry.get("type")), _UNKNOWN_ACTIONS))
        plan.append(item)
    return plan


def self_test() -> int:
    # 官方：可达 official_verified，但动作必须含快照与锚点
    off = match("mhlw.go.jp", theme="japan")
    assert off["allowed"] and off["ceiling"] == "official_verified"
    assert any("anchor" in a for a in off["actions"])

    # 子域继承注册域，裁决与动作一致
    assert match("data.mhlw.go.jp", theme="japan")["allowed"]

    # 媒体：封顶 multi_confirmed，动作含「需核实原文」
    med = match("asahi.com", theme="japan")
    assert med["allowed"] and med["ceiling"] == "multi_confirmed"
    assert any("需核实原文" in a for a in med["actions"])

    # 行业/平台：封顶 single_source，禁止进入事实结论
    ind = match("jta.or.jp", theme="japan")
    assert ind["ceiling"] == "single_source"
    plat = match("truck-bank.net", theme="japan")
    assert plat["ceiling"] == "single_source"

    # 禁用/未登记：blocked 且动作指向申请—裁定—留痕
    bad = match("example-gossip.com", theme="japan")
    assert not bad["allowed"] and bad["ceiling"] == "blocked"
    assert any("申请—裁定—留痕" in a for a in bad["actions"])
    assert match("unknown-site.example", theme="japan")["actions"] == _UNKNOWN_ACTIONS

    # 采集工单：按 priority 升序，字段齐全
    plan = plan_collection("economy")
    assert plan, "economy 采集工单不得为空"
    prios = [p["priority"] for p in plan]
    assert prios == sorted(prios), "工单须按 priority 升序"
    assert all({"domain", "type", "ceiling", "actions"} <= set(p) for p in plan)

    print("[OK] 采集路由自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
