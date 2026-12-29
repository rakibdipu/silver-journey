"""Travel planner, conflict detector, and budget summary engine."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any

from .models import Booking, BookingCategory, BookingStatus, Trip


class TravelPlanner:
    """Manages trips, reservations, conflict checks, and budget reporting."""

    def __init__(self) -> None:
        self._trips: dict[str, Trip] = {}

    def add_trip(self, trip: Trip) -> Trip:
        self._trips[trip.trip_id] = trip
        return trip

    def get_trip(self, trip_id: str) -> Trip:
        if trip_id not in self._trips:
            raise KeyError(f"Trip not found: {trip_id!r}")
        return self._trips[trip_id]

    def add_booking(self, trip_id: str, booking: Booking) -> Booking:
        trip = self.get_trip(trip_id)
        if booking.start_date < trip.start_date or booking.end_date > trip.end_date:
            raise ValueError(
                f"Booking {booking.title!r} falls outside trip dates "
                f"({trip.start_date} to {trip.end_date})."
            )
        trip.bookings.append(booking)
        trip.bookings.sort(key=lambda b: (b.start_date, b.title))
        return booking

    def set_booking_status(
        self,
        trip_id: str,
        booking_id: str,
        status: BookingStatus,
    ) -> Booking:
        trip = self.get_trip(trip_id)
        for booking in trip.bookings:
            if booking.booking_id == booking_id:
                booking.status = status
                return booking
        raise KeyError(f"Booking not found: {booking_id!r}")

    def find_conflicts(self, trip_id: str) -> list[tuple[Booking, Booking]]:
        """Detect overlapping active bookings in the same category."""
        trip = self.get_trip(trip_id)
        conflicts: list[tuple[Booking, Booking]] = []
        for i in range(len(trip.bookings)):
            for j in range(i + 1, len(trip.bookings)):
                if trip.bookings[i].overlaps(trip.bookings[j]):
                    conflicts.append((trip.bookings[i], trip.bookings[j]))
        return conflicts

    def budget_summary(self, trip_id: str) -> dict[str, Any]:
        """Calculate spend totals by category and remaining budget."""
        trip = self.get_trip(trip_id)
        by_category: dict[str, float] = defaultdict(float)
        total_spent = 0.0
        for booking in trip.bookings:
            if booking.status == BookingStatus.CANCELLED:
                continue
            by_category[booking.category.value] += booking.cost
            total_spent += booking.cost

        total_spent = round(total_spent, 2)
        remaining = round(trip.budget - total_spent, 2)
        return {
            "trip_id": trip.trip_id,
            "name": trip.name,
            "budget": trip.budget,
            "spent": total_spent,
            "remaining": remaining,
            "over_budget": remaining < 0,
            "by_category": {k: round(v, 2) for k, v in sorted(by_category.items())},
        }

    def export_trip_json(self, trip_id: str) -> str:
        """Serialize a full trip itinerary and budget report to JSON."""
        trip = self.get_trip(trip_id)
        payload = {
            "trip_id": trip.trip_id,
            "name": trip.name,
            "destination": trip.destination,
            "start_date": trip.start_date.isoformat(),
            "end_date": trip.end_date.isoformat(),
            "duration_days": trip.duration_days,
            "summary": self.budget_summary(trip_id),
            "bookings": [b.to_dict() for b in trip.bookings],
            "conflicts": [
                [a.booking_id, b.booking_id] for a, b in self.find_conflicts(trip_id)
            ],
        }
        return json.dumps(payload, indent=2)
