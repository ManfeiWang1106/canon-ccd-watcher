"""定时/编排：周期性搜索各站点 — 仅占位。"""

from __future__ import annotations

from ccd_watcher.config import Settings


def run_cycle(settings: Settings) -> None:
    """一轮：抓取 → 过滤 → 去重 → 通知。后续实现。"""
    raise NotImplementedError("调度与编排尚未实现")
