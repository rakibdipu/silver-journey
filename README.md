<p align="center">
  <img src="assets/banner.jpg" alt="SilverJourney Banner" width="100%">
</p>

# SilverJourney

Zero-dependency Python travel planning, budget tracking, and reservation conflict-detection engine.

> Upgraded from the original `raisavar/silver-journey` scaffold into a real, tested Python package.

## Features

- Structured `Trip` and `Booking` models with strict date/cost validation
- Booking lifecycle states (`PENDING`, `CONFIRMED`, `CANCELLED`)
- Same-category overlapping reservation conflict detection
- Category-wise budget summary & over-budget detection
- Clean JSON itinerary export

## Quick Usage

```python
from datetime import date
from silver_journey import Booking, BookingCategory, BookingStatus, TravelPlanner, Trip

planner = TravelPlanner()
trip = planner.add_trip(
    Trip("Sylhet Retreat", "Sylhet, BD", date(2026, 12, 10), date(2026, 12, 13), budget=300.0)
)
planner.add_booking(
    trip.trip_id,
    Booking("Resort Stay", BookingCategory.HOTEL, date(2026, 12, 10), date(2026, 12, 12), 180.0, status=BookingStatus.CONFIRMED),
)
print(planner.budget_summary(trip.trip_id))
```

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
