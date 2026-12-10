"""Airline Flights & CO2 Analyzer."""

from .models.factory import FlightFactory
from .data.loader import load_flights

__all__ = ["FlightFactory", "load_flights"]
