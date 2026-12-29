"""SilverJourney: Zero-dependency travel planning and booking engine."""

from .models import Booking, BookingCategory, BookingStatus, Trip
from .planner import TravelPlanner

__all__ = ["Booking", "BookingCategory", "BookingStatus", "TravelPlanner", "Trip"]
__version__ = "0.1.0"
