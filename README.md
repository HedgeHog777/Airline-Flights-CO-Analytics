# Airline Flights & CO₂ Analyzer

An object-oriented Python project for analyzing airline flight data, estimating CO₂ emissions, and evaluating flight punctuality. The project is designed to be explored and demonstrated in **Jupyter Notebook**.

## Project overview

The analyzer processes flight records stored in CSV files. It supports three flight categories:

- **Domestic flights** — passenger transportation within a country.
- **International flights** — passenger transportation between countries.
- **Cargo flights** — freight transportation.

Each category has its own class, capacity limit, emission factor, and punctuality rule.

## Assignment rules

| Flight type | Maximum load | CO₂ factor | Considered on time |
|---|---:|---:|---:|
| Domestic | 180 passengers | 0.15 kg / passenger-km | Delay ≤ 15 min |
| International | 220 passengers | 0.11 kg / passenger-km | Delay ≤ 15 min |
| Cargo | 100 tonnes | 0.60 kg / tonne-km | Delay ≤ 60 min |

These simplified coefficients and thresholds come from the assignment. They are intended for educational calculations, not as verified real-world aircraft emission measurements.

## Implemented functionality

- Object-oriented flight model using an abstract base class, inheritance, and polymorphism.
- Factory pattern for creating flight objects from CSV records.
- CSV loading and input validation.
- Flight-specific CO₂ calculations and punctuality checks.
- Required operational and environmental statistics:
  1. Total CO₂ emissions by flight type.
  2. CO₂ emissions per passenger on passenger routes.
  3. On-time rate by flight type.
  4. Busiest airport by total arrivals and departures.
  5. Average delay by route.
  6. Average load factor as an additional statistic.
- Unit tests for flight models, CSV loading, and analytics.

## Project structure

```text
.
├── data/
│   └── sample_flights.csv
├── notebooks/
│   └── airline_analysis.ipynb
├── src/
│   └── airline_analyzer/
│       ├── models/
│       │   ├── base.py
│       │   ├── flights.py
│       │   └── factory.py
│       ├── data/
│       │   └── loader.py
│       └── statistics/
│           └── analytics.py
└── tests/
    ├── test_flights.py
    └── test_loader_and_analytics.py
```

## Getting started

Python 3.10 or newer is required.

1. Clone the repository and open its directory.
2. Create and activate a virtual environment.
3. Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

4. Start JupyterLab:

```bash
jupyter lab
```

5. Open `notebooks/airline_analysis.ipynb` and run the cells from top to bottom.

The notebook is the main entry point for demonstration and analysis. The implementation remains in reusable Python modules under `src/`.

## CSV format

The input file must contain these columns:

```text
flight_no,type,origin,destination,date,distance_km,load,delay_min
```

Example:

```csv
flight_no,type,origin,destination,date,distance_km,load,delay_min
FL101,domestic,KBP,LWO,2026-07-01,470,142,12
FL202,international,KBP,MUC,2026-07-01,1430,168,0
CG303,cargo,KBP,FRA,2026-07-02,1520,38.5,45
```

Two datasets are provided under `data/raw/`:\n\n- `sample_flights.csv` — the six-row sample from the assignment, including the two intentionally invalid records used to demonstrate validation.\n- `flights_demo.csv` — 150 valid, synthetic records for a broader analysis demonstration. These are generated educational data, not real airline operational statistics.

## Running tests

From the repository root:

```bash
pytest
```

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
