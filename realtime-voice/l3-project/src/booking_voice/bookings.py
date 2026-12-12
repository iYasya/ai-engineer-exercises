"""Booking storage. `FakeBookingStore` is working test infrastructure (seeded, in-memory);
the real one would sit on PostgreSQL behind the same `BookingStore` protocol."""

from __future__ import annotations

import asyncio
from datetime import datetime, timedelta
from typing import Protocol

from booking_voice.models import Booking, Slot


class BookingStore(Protocol):
    async def free_slots(self, day: datetime) -> list[Slot]: ...
    async def book(self, slot_id: str, customer_name: str) -> Booking:
        """Raise `SlotTakenError` when the slot is not free, `KeyError` for an unknown slot."""
        ...

    async def cancel(self, booking_id: str) -> Booking: ...
    async def all_bookings(self) -> list[Booking]: ...


class SlotTakenError(Exception):
    pass


class FakeBookingStore:
    """Seeded: nine 30-minute slots from 09:00 on `day`, one provider. `latency` (seconds) delays
    `free_slots` to simulate a slow 2-3 s lookup."""

    def __init__(self, day: datetime, latency: float = 0.0) -> None:
        self.latency = latency
        self._slots = {
            f"slot-{i}": Slot(
                slot_id=f"slot-{i}",
                starts_at=day.replace(hour=9, minute=0) + timedelta(minutes=30 * i),
                provider="dr-smith",
            )
            for i in range(9)
        }
        self._bookings: dict[str, Booking] = {}

    async def free_slots(self, day: datetime) -> list[Slot]:
        await asyncio.sleep(self.latency)
        taken = {b.slot_id for b in self._bookings.values() if b.status == "confirmed"}
        return [
            s
            for s in self._slots.values()
            if s.slot_id not in taken and s.starts_at.date() == day.date()
        ]

    async def book(self, slot_id: str, customer_name: str) -> Booking:
        if slot_id not in self._slots:
            raise KeyError(slot_id)
        if any(b.slot_id == slot_id and b.status == "confirmed" for b in self._bookings.values()):
            raise SlotTakenError(slot_id)
        booking = Booking(
            booking_id=f"bk-{len(self._bookings) + 1}", slot_id=slot_id, customer_name=customer_name
        )
        self._bookings[booking.booking_id] = booking
        return booking

    async def cancel(self, booking_id: str) -> Booking:
        booking = self._bookings[booking_id]
        booking.status = "cancelled"
        return booking

    async def all_bookings(self) -> list[Booking]:
        return list(self._bookings.values())


class PgBookingStore:
    """`BookingStore` over the PostgreSQL `bookings` table (see `docker/init.sql`), same contract
    as `FakeBookingStore`; `book` must be atomic (no double booking under concurrent calls).
    Add a driver (`psycopg`/`asyncpg`) yourself. Used by `integration` tests only."""

    def __init__(self, dsn: str) -> None:
        raise NotImplementedError

    async def free_slots(self, day: datetime) -> list[Slot]:
        raise NotImplementedError

    async def book(self, slot_id: str, customer_name: str) -> Booking:
        raise NotImplementedError

    async def cancel(self, booking_id: str) -> Booking:
        raise NotImplementedError

    async def all_bookings(self) -> list[Booking]:
        raise NotImplementedError
