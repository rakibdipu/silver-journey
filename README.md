<p align="center">
  <img src="assets/banner.jpg" alt="SilverJourney Banner" width="100%">
</p>

<h1 align="center">SilverJourney</h1>

<p align="center">
  <strong>Zero-dependency Python travel planning, budget tracking &amp; booking conflict-detection engine.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Dependencies-Zero-0EA5E9" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Tests-1%2F1%20passing-10B981" alt="Tests Passing">
  <img src="https://img.shields.io/badge/License-MIT-F59E0B" alt="MIT License">
</p>

---

## Overview

**SilverJourney** models trips and reservations with strict validation, detects overlapping same-category booking conflicts, tracks category-wise spending against a budget, and exports clean JSON itineraries — zero external packages required.

## Features

- **Validated Domain Models**: `Trip` and `Booking` enforce valid date ranges and non-negative costs.
- **Booking Lifecycle**: track `PENDING`, `CONFIRMED`, and `CANCELLED` reservations.
- **Conflict Detection**: `find_conflicts()` flags overlapping active bookings in the same category (e.g., double-booked hotels).
- **Budget Breakdown**: `budget_summary()` aggregates spend by category and flags over-budget trips (excluding cancelled bookings).
- **JSON Export**: `export_trip_json()` outputs the full itinerary, budget report, and conflict pairs.

## Project Structure

```text
silver-journey/
├── assets/
│   └── banner.jpg              # Hero banner
├── src/
│   └── silver_journey/
│       ├── __init__.py         # Public API exports
│       ├── models.py           # Trip, Booking, BookingCategory, BookingStatus
│       └── planner.py          # TravelPlanner, conflict & budget logic
├── tests/
│   └── test_silver_journey.py  # Unit tests
├── pyproject.toml
└── README.md
```

## Installation

```bash
git clone https://github.com/rakibdipu/silver-journey.git
cd silver-journey
pip install -e .
```

## Quick Start

```python
from datetime import date
from silver_journey import Booking, BookingCategory, BookingStatus, TravelPlanner, Trip

planner = TravelPlanner()
trip = planner.add_trip(
    Trip("Sylhet Retreat", "Sylhet, BD", date(2026, 12, 10), date(2026, 12, 13), budget=300.0)
)
planner.add_booking(
    trip.trip_id,
    Booking(
        title="Hill View Resort",
        category=BookingCategory.HOTEL,
        start_date=date(2026, 12, 10),
        end_date=date(2026, 12, 12),
        cost=180.0,
        status=BookingStatus.CONFIRMED,
    ),
)

print(planner.budget_summary(trip.trip_id))
print("Conflicts:", planner.find_conflicts(trip.trip_id))
print(planner.export_trip_json(trip.trip_id))
```

## API Reference

| Symbol | Purpose |
|---|---|
| `Trip` | Holds destination, date window, budget, `duration_days`, and bookings. |
| `Booking` | Individual reservation with `overlaps()` check and `to_dict()` serializer. |
| `TravelPlanner` | `add_trip`, `add_booking`, `set_booking_status`, `find_conflicts`, `budget_summary`, `export_trip_json`. |

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT License
