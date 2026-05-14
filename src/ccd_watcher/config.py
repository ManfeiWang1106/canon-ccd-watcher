"""配置加载：环境变量 + 默认值（PRD 关键词、价格阈值等）。"""

from __future__ import annotations

import os
from dataclasses import dataclass, field


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return int(raw)


@dataclass(frozen=True)
class Settings:
    """运行时可调参数；敏感信息仅来自环境变量。"""

    price_max_jpy: int = field(default_factory=lambda: _env_int("CCD_PRICE_MAX_JPY", 10_000))
    keywords: tuple[str, ...] = (
        "Canon IXY",
        "Canon PowerShot",
        "Canon Digital IXUS",
    )
    smtp_host: str = field(default_factory=lambda: os.environ.get("CCD_SMTP_HOST", "smtp.gmail.com"))
    smtp_port: int = field(default_factory=lambda: _env_int("CCD_SMTP_PORT", 587))
    smtp_user: str = field(default_factory=lambda: os.environ.get("CCD_SMTP_USER", ""))
    smtp_password: str = field(default_factory=lambda: os.environ.get("CCD_SMTP_PASSWORD", ""))
    notify_to: str = field(default_factory=lambda: os.environ.get("CCD_NOTIFY_TO", ""))
    history_path: str = field(
        default_factory=lambda: os.environ.get("CCD_HISTORY_PATH", "data/notified.json")
    )


def load_settings() -> Settings:
    return Settings()
