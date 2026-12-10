"""CSV loading utilities."""

import csv
from pathlib import Path

from airline_analyzer.models.factory import FlightFactory


def load_flights(path: str | Path, *, skip_invalid: bool = False):
    """Load flights from CSV.

    By default, the first invalid row raises ValueError. When skip_invalid is
    true, invalid rows are skipped and their details are returned separately.
    """
    flights = []
    errors = []

    with Path(path).open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {
            "flight_no", "type", "origin", "destination", "date",
            "distance_km", "load", "delay_min",
        }
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            missing = sorted(required - set(reader.fieldnames or []))
            raise ValueError(f"CSV is missing required columns: {', '.join(missing)}")

        for line_number, row in enumerate(reader, start=2):
            try:
                flights.append(FlightFactory.create(row))
            except (TypeError, ValueError) as exc:
                message = f"line {line_number}: {exc}"
                if not skip_invalid:
                    raise ValueError(message) from exc
                errors.append(message)

    return (flights, errors) if skip_invalid else flights
