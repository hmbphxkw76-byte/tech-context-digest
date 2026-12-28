"""来源政策：允许与禁用的唯一裁决入口。

依据 engine/docs/rebuild-blueprint.md §11。历史冲突域名在
``source_policy.json::conflicts_resolved`` 逐个裁定。
匹配规则：完整注册域精确匹配，或其子域显式继承（``data.stats.gov.cn``
命中 ``stats.gov.cn``）；不做「末两段」归一，避免整段公共后缀被放行。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POLICY_PATH = Path(__file__).with_name("source_policy.json")


def load_policy(path: Path = POLICY_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _norm(host: str) -> str:
    return (host or "").strip().lower().removeprefix("www.")


def _matches(domain: str, pattern: str) -> bool:
    """pattern 为注册域：允许其本身与其子域。"""
    d, p = _norm(domain), _norm(pattern)
    return bool(d) and bool(p) and (d == p or d.endswith("." + p))


def check_domain(domain: str, policy: dict | None = None) -> tuple[bool, str]:
    """返回 (是否允许入库, 原因)。豁免需留痕，不在本函数静默放行。"""
    policy = policy or load_policy()

    for item in policy.get("conflicts_resolved", []):
        if _matches(domain, item["domain"]):
            verdict = item["verdict"]
            if verdict == "blocked":
                return False, f"禁用域名：{item['reason']}"
            return True, f"有限允许（{verdict}）：{item['reason']}"

    if any(_matches(domain, item) for item in policy.get("blocked_domains", [])):
        return False, "命中禁用名单"

    if any(_matches(domain, item) for item in policy.get("allowed_domains", [])):
        return True, "白名单命中（含子域）"

    return False, "未登记域名，须走申请—裁定—留痕流程"


def check_items(items: list[dict], policy: dict | None = None) -> list[str]:
    problems = []
    for item in items:
        ok, why = check_domain(item.get("domain", ""), policy)
        if not ok:
            problems.append(f"{item.get('item_id', '?')}: {why}")
    return problems


def self_test() -> int:
    policy = load_policy()
    assert check_domain("imf.org", policy)[0]
    assert check_domain("data.stats.gov.cn", policy)[0], "官方子域应继承白名单"
    assert not check_domain("evil.gov.cn", policy)[0], "整段 gov.cn 不应被放行"
    assert not check_domain("example-gossip.com", policy)[0]
    assert not check_domain("unknown-site.example", policy)[0]
    ok, why = check_domain("mp.weixin.qq.com", policy)
    assert ok and "lead_only" in why
    print("[OK] 来源政策自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
