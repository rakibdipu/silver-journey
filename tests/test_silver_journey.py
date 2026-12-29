import json
import unittest
from datetime import date

from silver_journey import (
    Booking,
    BookingCategory,
    BookingStatus,
    TravelPlanner,
    Trip,
)


class TestSilverJourney(unittest.TestCase):
    def test_booking_budget_conflicts_and_export(self) -> None:
        planner = TravelPlanner()
        trip = planner.add_trip(
            Trip(
                name="Cox's Bazar Escape",
                destination="Cox's Bazar, BD",
                start_date=date(2026, 12, 1),
                end_date=date(2026, 12, 5),
                budget=600.0,
            )
        )
        b1 = planner.add_booking(
            trip.trip_id,
            Booking(
                title="Dhaka -> Cox's Bazar Flight",
                category=BookingCategory.FLIGHT,
                start_date=date(2026, 12, 1),
                end_date=date(2026, 12, 1),
                cost=120.0,
                status=BookingStatus.CONFIRMED,
            ),
        )
        b2 = planner.add_booking(
            trip.trip_id,
            Booking(
                title="Sea View Resort",
                category=BookingCategory.HOTEL,
                start_date=date(2026, 12, 1),
                end_date=date(2026, 12, 4),
                cost=320.0,
                status=BookingStatus.CONFIRMED,
            ),
        )
        # Overlapping hotel booking -> flagged as conflict until cancelled.
        b3 = planner.add_booking(
            trip.trip_id,
            Booking(
                title="Backup Hotel",
                category=BookingCategory.HOTEL,
                start_date=date(2026, 12, 2),
                end_date=date(2026, 12, 3),
                cost=200.0,
            ),
        )
        self.assertEqual(trip.duration_days, 5)
        self.assertEqual(len(planner.find_conflicts(trip.trip_id)), 1)
        self.assertTrue(planner.budget_summary(trip.trip_id)["over_budget"])

        planner.set_booking_status(trip.trip_id, b3.booking_id, BookingStatus.CANCELLED)
        self.assertEqual(planner.find_conflicts(trip.trip_id), [])
        summary = planner.budget_summary(trip.trip_id)
        self.assertEqual(summary["spent"], 440.0)
        self.assertEqual(summary["remaining"], 160.0)
        self.assertFalse(summary["over_budget"])

        data = json.loads(planner.export_trip_json(trip.trip_id))
        self.assertEqual(len(data["bookings"]), 3)
        self.assertEqual(b1.category, BookingCategory.FLIGHT)
        self.assertEqual(b2.category, BookingCategory.HOTEL)


if __name__ == "__main__":
    unittest.main()
