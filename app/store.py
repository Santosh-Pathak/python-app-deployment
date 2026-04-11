"""In-memory item list (resets on process restart)."""

from __future__ import annotations

import threading
from typing import List

from app.models import CooldownItem, utcnow

_lock = threading.Lock()
_items: List[CooldownItem] = []
_next_id = 1


def reset() -> None:
    global _items, _next_id
    with _lock:
        _items = []
        _next_id = 1


def list_items_newest_first() -> List[CooldownItem]:
    with _lock:
        return sorted(_items, key=lambda i: i.created_at, reverse=True)


def add_item(title: str, note: str, cooldown_days: int) -> CooldownItem:
    global _next_id
    with _lock:
        item = CooldownItem(
            id=_next_id,
            title=title,
            note=note,
            cooldown_days=cooldown_days,
            created_at=utcnow(),
        )
        _next_id += 1
        _items.append(item)
        return item


def delete_item(item_id: int) -> bool:
    with _lock:
        for idx, it in enumerate(_items):
            if it.id == item_id:
                _items.pop(idx)
                return True
        return False
