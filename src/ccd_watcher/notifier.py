"""邮件通知（Gmail SMTP）— 仅占位接口，后续实现 SSL/TLS 发送。"""

from __future__ import annotations

from ccd_watcher.config import Settings
from ccd_watcher.models import Listing


def send_listing_alert(listing: Listing, settings: Settings) -> None:
    """发送单条商品通知。完整实现需校验 settings 中 SMTP 字段。"""
    raise NotImplementedError("Gmail SMTP 发送尚未实现")
