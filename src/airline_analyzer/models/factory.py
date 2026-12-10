"""Factory that creates concrete flight objects from CSV records."""

from datetime import date
from typing import Mapping

from .flights import CargoFlight, DomesticFlight, InternationalFlight


class FlightFactory:
    _FLIGHT_TYPES = {
        "domestic": DomesticFlight,
        "international": InternationalFlight,
        "cargo": CargoFlight,
    }

    @classmethod
    def create(cls, record: Mapping[str, str]):
        try:
            flight_type = record["type"].strip().lower()
            model = cls._FLIGHT_TYPES[flight_type]
            return model(
                flight_no=record["flight_no"].strip(),
                origin=record["origin"].strip().upper(),
                destination=record["destination"].strip().upper(),
                flight_date=date.fromisoformat(record["date"].strip()),
                distance_km=float(record["distance_km"]),
                load=float(record["load"]),
                delay_min=float(record["delay_min"]),
            )
        except KeyError as exc:
            if str(exc).strip("'") == "type":
                raise ValueError("Missing required field: type") from exc
            if exc.args and exc.args[0] in cls._FLIGHT_TYPES:
                raise
            raise ValueError(f"Missing required field: {exc.args[0]}") from exc
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid flight record: {exc}") from exc
