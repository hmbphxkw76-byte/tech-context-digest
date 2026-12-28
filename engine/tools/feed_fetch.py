"""RSS / Atom 抓取与解析原语（**采集语义单一事实源**）。

由 ``hot-news-monitor/app/fetch.py`` 抽取而来：热点监测应用与 agent 采集器
（``engine/agents/tools.py``）共用同一套 ``item_id`` / 日期归一 / feed 解析口径，
避免两处平行实现导致去重键与来源登记分裂。

仅标准库；返回轻量 dict，由调用方决定包装为 ``NewsItem`` 或 P2 ``RawItem``。
"""
from __future__ import annotations

import hashlib
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

USER_AGENT = (
    "TechLifeResearch-HotNewsMonitor/1.0 "
    "(local research dashboard; contact: repository maintainer)"
)

ACCEPT_HEADER = "application/rss+xml, application/xml, text/xml, */*"


def to_iso(value: str) -> str:
    """RFC822 / ISO 日期统一为 UTC ISO8601（无法解析时返回原串截断）。"""
    value = (value or "").strip()
    if not value:
        return ""
    dt: datetime | None = None
    try:
        dt = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        dt = None
    if dt is None:
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return value[:19]
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def strip_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", " ", text or "").strip()


def feed_item_id(url: str, title: str) -> str:
    """采集条目 ID（跨应用统一）：sha1(url 或 title) 前 12 位。"""
    basis = url.strip() or title.strip()
    return hashlib.sha1(basis.encode("utf-8")).hexdigest()[:12]


def parse_feed(xml_bytes: bytes, source: dict[str, Any]) -> list[dict[str, Any]]:
    """解析 RSS 2.0 / Atom -> 轻量条目 dict（不做跨源去重）。

    字段与 ``NewsItem`` 对齐：id / title / url / source_id / source_name /
    tier / published_at / summary。
    """
    root = ET.fromstring(xml_bytes)
    tag = root.tag.lower()
    entries: list[tuple[str, str, str, str]] = []  # title, url, date, desc
    if tag.endswith("rss") or root.find(".//item") is not None:
        for node in root.iter("item"):
            title = (node.findtext("title") or "").strip()
            link = (node.findtext("link") or "").strip()
            date = node.findtext("pubDate") or node.findtext(
                "{http://purl.org/dc/elements/1.1/}date") or ""
            desc = node.findtext("description") or ""
            if title and link:
                entries.append((title, link, date, desc))
    else:  # Atom
        ns = "{http://www.w3.org/2005/Atom}"
        for node in root.iter(f"{ns}entry"):
            title = (node.findtext(f"{ns}title") or "").strip()
            link = ""
            for ln in node.findall(f"{ns}link"):
                href = ln.get("href", "")
                if href and (ln.get("rel") in (None, "alternate")):
                    link = href
                    break
            date = node.findtext(f"{ns}updated") or node.findtext(f"{ns}published") or ""
            desc = node.findtext(f"{ns}summary") or node.findtext(f"{ns}content") or ""
            if title and link:
                entries.append((title, link, date, desc))

    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for title, url, date, desc in entries:
        iid = feed_item_id(url, title)
        if iid in seen:
            continue
        seen.add(iid)
        out.append({
            "id": iid,
            "title": strip_tags(title),
            "url": url,
            "source_id": str(source["id"]),
            "source_name": str(source["name"]),
            "tier": str(source.get("tier", "media")),
            "published_at": to_iso(date),
            "summary": strip_tags(desc)[:300],
        })
    return out


def download(url: str, timeout: float = 10.0) -> tuple[bytes | None, int, str]:
    """下载正文 -> (payload, status, note)。异常不抛出。"""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": ACCEPT_HEADER})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read(), int(getattr(response, "status", 200)), ""
    except urllib.error.HTTPError as exc:
        return None, int(exc.code), f"HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001 - 抓取边界必须结构化
        return None, -1, type(exc).__name__


def probe(url: str, timeout: float = 8.0) -> dict[str, Any]:
    """单 URL 可达性探测 -> {ok, status, elapsed_ms, note}。"""
    t0 = time.monotonic()
    payload, code, note = download(url, timeout)
    elapsed = int((time.monotonic() - t0) * 1000)
    if payload is not None and 200 <= code < 400:
        return {"ok": True, "status": code, "elapsed_ms": elapsed, "note": ""}
    return {"ok": False, "status": code, "elapsed_ms": elapsed,
            "note": note or f"HTTP {code}"}


__all__ = [
    "USER_AGENT",
    "to_iso",
    "strip_tags",
    "feed_item_id",
    "parse_feed",
    "download",
    "probe",
]
