"""Yahoo 拍卖（ヤフオク）— 占位。"""

from __future__ import annotations

from ccd_watcher.models import Listing
from ccd_watcher.scrapers.base import BaseScraper


class YahooAuctionScraper(BaseScraper):
    source = "yahoo_auction"

    def fetch_recent(self) -> list[Listing]:
        raise NotImplementedError
