"""Aggregate statistics for a collection of flights."""

from collections import Counter, defaultdict
from statistics import mean

from airline_analyzer.models.flights import CargoFlight


def summarize_flights(flights):
    """Return all required assignment statistics as a plain dictionary."""
    emissions_by_type = defaultdict(float)
    on_time_by_type = defaultdict(lambda: {"total": 0, "on_time": 0})
    airport_movements = Counter()
    delays_by_route = defaultdict(list)
    passenger_co2_by_route = defaultdict(float)
    passenger_count_by_route = defaultdict(float)

    for flight in flights:
        kind = flight.__class__.__name__.replace("Flight", "").lower()
        route = f"{flight.origin}-{flight.destination}"

        emissions_by_type[kind] += flight.co2_kg()
        on_time_by_type[kind]["total"] += 1
        on_time_by_type[kind]["on_time"] += int(flight.is_on_time())
        airport_movements[flight.origin] += 1
        airport_movements[flight.destination] += 1
        delays_by_route[route].append(flight.delay_min)

        if not isinstance(flight, CargoFlight):
            passenger_co2_by_route[route] += flight.co2_kg()
            passenger_count_by_route[route] += flight.load

    on_time_rates = {
        kind: 100 * values["on_time"] / values["total"]
        for kind, values in on_time_by_type.items()
    }
    co2_per_passenger = {
        route: passenger_co2_by_route[route] / passenger_count_by_route[route]
        for route in passenger_count_by_route
        if passenger_count_by_route[route] > 0
    }

    return {
        "total_co2_kg_by_type": dict(emissions_by_type),
        "co2_kg_per_passenger_by_route": co2_per_passenger,
        "on_time_rate_percent_by_type": on_time_rates,
        "busiest_airport": (
            {"airport": airport_movements.most_common(1)[0][0],
             "movements": airport_movements.most_common(1)[0][1]}
            if airport_movements else None
        ),
        "average_delay_min_by_route": {
            route: mean(delays) for route, delays in delays_by_route.items()
        },
        "average_load_factor_percent": (
            100 * mean(f.load / f.MAX_LOAD for f in flights)
            if flights else 0.0
        ),
    }
