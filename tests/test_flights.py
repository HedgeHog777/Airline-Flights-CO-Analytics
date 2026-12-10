from datetime import date

import pytest

from airline_analyzer.models.flights import (
    CargoFlight, DomesticFlight, InternationalFlight,
)


def test_domestic_emissions_and_punctuality():
    flight = DomesticFlight("FL1", "KBP", "LWO", date(2026, 7, 1), 470, 142, 15)
    assert flight.co2_kg() == pytest.approx(10011)
    assert flight.is_on_time() is True


def test_international_delay_threshold():
    flight = InternationalFlight("FL2", "KBP", "MUC", date(2026, 7, 1), 1430, 168, 16)
    assert flight.is_on_time() is False


def test_cargo_uses_tonne_kilometres():
    flight = CargoFlight("CG3", "KBP", "FRA", date(2026, 7, 2), 1520, 38.5, 60)
    assert flight.co2_kg() == pytest.approx(35088)
    assert flight.is_on_time() is True


def test_negative_delay_is_valid():
    flight = CargoFlight("CG4", "FRA", "KBP", date(2026, 7, 4), 1520, 41, -10)
    assert flight.is_on_time() is True


def test_capacity_is_validated():
    with pytest.raises(ValueError):
        DomesticFlight("FL5", "KBP", "LWO", date(2026, 7, 1), 470, 181, 0)
