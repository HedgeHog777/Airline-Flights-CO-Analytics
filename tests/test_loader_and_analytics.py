from pathlib import Path

from airline_analyzer.data.loader import load_flights
from airline_analyzer.statistics.analytics import summarize_flights


def test_sample_dataset_loads_and_invalid_rows_can_be_skipped():
    path = Path("data/sample_flights.csv")
    flights = load_flights(path)
    assert len(flights) == 6

    summary = summarize_flights(flights)
    assert set(summary["total_co2_kg_by_type"]) == {"domestic", "international", "cargo"}
    assert summary["busiest_airport"]["airport"]


def test_skip_invalid_returns_errors(tmp_path):
    csv_file = tmp_path / "flights.csv"
    csv_file.write_text(
        "flight_no,type,origin,destination,date,distance_km,load,delay_min\n"
        "FL1,domestic,KBP,LWO,2026-07-01,470,181,0\n",
        encoding="utf-8",
    )
    flights, errors = load_flights(csv_file, skip_invalid=True)
    assert flights == []
    assert len(errors) == 1
