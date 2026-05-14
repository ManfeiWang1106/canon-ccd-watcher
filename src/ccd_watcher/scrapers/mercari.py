"""Mercari（メルカリ）— 占位。"""

from __future__ import annotations

from ccd_watcher.models import Listing
from ccd_watcher.scrapers.base import BaseScraper


class MercariScraper(BaseScraper):
    source = "mercari"

    def fetch_recent(self) -> list[Listing]:
        raise NotImplementedError
