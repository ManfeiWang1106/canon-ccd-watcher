"""Yahoo 闲置（ヤフフリマ）— 占位。"""

from __future__ import annotations

from ccd_watcher.models import Listing
from ccd_watcher.scrapers.base import BaseScraper


class YahooFurimaScraper(BaseScraper):
    source = "yahoo_furima"

    def fetch_recent(self) -> list[Listing]:
        raise NotImplementedError
