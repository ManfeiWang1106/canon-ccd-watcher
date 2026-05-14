"""各站点抓取器公共接口。"""

from __future__ import annotations

from abc import ABC, abstractmethod

from ccd_watcher.models import Listing


class BaseScraper(ABC):
    """统一返回 Listing 列表；具体 HTTP 与 BeautifulSoup 在各子类实现。"""

    source: str

    @abstractmethod
    def fetch_recent(self) -> list[Listing]:
        """拉取近期/搜索结果页中的商品条目（由子类定义范围）。"""
        ...
