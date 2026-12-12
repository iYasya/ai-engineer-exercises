"""RAID (risks, assumptions, issues, dependencies) log."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from poc_scoping.models import RaidItem, RaidKind, RaidStatus


def load_raid_log(path: Path) -> RaidLog:
    """Load your RAID log (e.g. `data/raid_log.json`, a list of `RaidItem` objects) into a
    `RaidLog`. `ValueError` on a schema mismatch or duplicate id, `FileNotFoundError` if the file
    is missing."""
    raise NotImplementedError


class RaidLog:
    """In-memory RAID log with unique ids."""

    def __init__(self, items: list[RaidItem] | None = None) -> None:
        self._items: dict[str, RaidItem] = {}
        for item in items or []:
            self.add(item)

    def add(self, item: RaidItem) -> None:
        """Add an item. Raises `ValueError` on a duplicate id, or on a risk with no
        probability and impact."""
        raise NotImplementedError

    def set_status(self, item_id: str, status: RaidStatus) -> None:
        """Change an item's status. Raises `KeyError` for an unknown id."""
        raise NotImplementedError

    def open_items(self, kind: RaidKind | None = None) -> list[RaidItem]:
        """Items that are not closed, optionally of one kind, in insertion order."""
        raise NotImplementedError

    def overdue(self, today: date) -> list[RaidItem]:
        """Open items whose `due` date is before `today`."""
        raise NotImplementedError

    def top_risks(self, n: int) -> list[RaidItem]:
        """Open risks by probability * impact, highest first. Raises `ValueError` if n < 1."""
        raise NotImplementedError
