"""Domain models for SilverJourney travel planning and booking."""

from __future__ import annotations

import uuid
from dataclasses import asdict, dataclass, field
from datetime import date
from enum import Enum
from typing import Any


class BookingCategory(str, Enum):
    FLIGHT = "flight"
    HOTEL = "hotel"
    TRAIN = "train"
    ACTIVITY = "activity"
    TRANSPORT = "transport"


class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


@dataclass
class Booking:
    """Single reservation within a trip."""

    title: str
    category: BookingCategory
    start_date: date
    end_date: date
    cost: float
    currency: str = "USD"
    provider: str = ""
    status: BookingStatus = BookingStatus.PENDING
    booking_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])

    def __post_init__(self) -> None:
        if self.end_date < self.start_date:
            raise ValueError("end_date cannot be earlier than start_date.")
        if self.cost < 0:
            raise ValueError("cost cannot be negative.")

    def overlaps(self, other: Booking) -> bool:
        """Return True if two active same-category reservations overlap in dates."""
        if (
            self.status == BookingStatus.CANCELLED
            or other.status == BookingStatus.CANCELLED
        ):
            return False
        if self.category != other.category:
            return False
        return self.start_date <= other.end_date and other.start_date <= self.end_date

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["category"] = self.category.value
        payload["status"] = self.status.value
        payload["start_date"] = self.start_date.isoformat()
        payload["end_date"] = self.end_date.isoformat()
        return payload


@dataclass
class Trip:
    """Top-level trip itinerary with budget limit and reservations."""

    name: str
    destination: str
    start_date: date
    end_date: date
    budget: float
    currency: str = "USD"
    trip_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    bookings: list[Booking] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.end_date < self.start_date:
            raise ValueError("Trip end_date cannot be earlier than start_date.")

    @property
    def duration_days(self) -> int:
        return (self.end_date - self.start_date).days + 1
