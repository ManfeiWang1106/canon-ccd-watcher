"""领域模型：各站点解析后的统一结构。"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Listing:
    """单条商品：标题、价格（日元）、详情页 URL、站点标识。"""

    title: str
    price_jpy: int
    url: str
    source: str  # e.g. "mercari", "yahoo_auction", "yahoo_furima"

    def stable_id(self) -> str:
        """用于去重：默认用 URL；若 URL 带追踪参数可在抓取层规范化。"""
        return self.url
