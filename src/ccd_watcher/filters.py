"""PRD 条件：关键词命中 + 价格上限。"""

from __future__ import annotations

from ccd_watcher.config import Settings
from ccd_watcher.models import Listing


def matches_keywords(title: str, keywords: tuple[str, ...]) -> bool:
    t = title.casefold()
    return any(k.casefold() in t for k in keywords)


def passes_price(listing: Listing, price_max_jpy: int) -> bool:
    return listing.price_jpy < price_max_jpy


def should_notify(listing: Listing, settings: Settings) -> bool:
    return matches_keywords(listing.title, settings.keywords) and passes_price(
        listing, settings.price_max_jpy
    )
