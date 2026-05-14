"""已通知历史：避免重复通知（PRD：Only notify new items）。"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Set


def load_notified_ids(path: str) -> Set[str]:
    p = Path(path)
    if not p.exists():
        return set()
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        return set()
    return {str(x) for x in data}


def append_notified_id(path: str, listing_id: str) -> None:
    """将新 id 追加到历史文件（占位：后续可改为原子写入或 SQLite）。"""
    raise NotImplementedError("持久化尚未实现")
