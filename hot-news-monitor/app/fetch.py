"""RSS / Atom 抓取与来源可达性探测（热点监测应用侧）。

解析、日期归一与条目 ID 口径已上移到 ``engine/tools/feed_fetch.py``
（采集语义单一事实源）；本模块只保留配置读取与 ``NewsItem`` 包装，
不再平行实现清洗逻辑。所有网络异常降级为状态记录，不抛出到调用方。
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

# 仓库根进 path，供 engine.tools（命名空间包）导入
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from engine.tools import feed_fetch as ff  # noqa: E402

from .models import NewsItem  # noqa: E402

USER_AGENT = ff.USER_AGENT
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "sources.json"


def load_config() -> dict[str, Any]:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def load_sources(config: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    cfg = config or load_config()
    return [dict(s) for s in cfg.get("sources", ()) if s.get("type") in ("rss", "atom")]


def _to_iso(value: str) -> str:
    return ff.to_iso(value)


def _strip_tags(text: str) -> str:
    return ff.strip_tags(text)


def _item_id(url: str, title: str) -> str:
    return ff.feed_item_id(url, title)


def parse_feed(xml_bytes: bytes, source: dict[str, Any]) -> list[NewsItem]:
    """解析 RSS 2.0 / Atom；返回该源的 NewsItem 列表（不做跨源去重）。"""
    return [NewsItem(**row) for row in ff.parse_feed(xml_bytes, source)]


def probe(url: str, timeout: float = 8.0) -> dict[str, Any]:
    """单 URL 可达性探测：-> {ok, status, elapsed_ms, note}。"""
    return ff.probe(url, timeout=timeout)


def fetch_source(source: dict[str, Any], timeout: float = 10.0) -> tuple[list[NewsItem], dict[str, Any]]:
    """抓取单个白名单源（单次请求）；-> (items, status_record)。异常不抛出。"""
    url = str(source.get("url", ""))
    t0 = time.monotonic()
    st: dict[str, Any] = {"source_id": source.get("id"), "url": url}
    payload, code, note = ff.download(url, timeout)
    elapsed = int((time.monotonic() - t0) * 1000)
    if payload is None:
        st.update({"ok": False, "status": code, "elapsed_ms": elapsed,
                   "fetched": 0, "note": note})
        return [], st
    items = parse_feed(payload, source)
    st.update({"ok": 200 <= code < 400, "status": code,
               "elapsed_ms": elapsed, "fetched": len(items)})
    if 200 <= code < 400 and not items:
        st["note"] = f"feed_parsed_empty ({source.get('type', 'feed')})"
    return items, st
