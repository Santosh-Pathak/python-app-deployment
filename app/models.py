from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class CooldownItem:
    id: int
    title: str
    note: str
    cooldown_days: int
    created_at: datetime

    @property
    def unlocks_at(self) -> datetime:
        return self.created_at + timedelta(days=self.cooldown_days)

    @property
    def is_ready(self) -> bool:
        return utcnow() >= self.unlocks_at
