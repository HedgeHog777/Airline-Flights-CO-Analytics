# Airline Flights & CO₂ Analyzer

An object-oriented Python application for analyzing airline flight data, estimating CO₂ emissions, and evaluating flight punctuality.

## Overview

The project processes airline flight records stored in CSV files and provides analytical insights into flight operations and estimated carbon emissions.

It covers three flight categories:

- **Domestic flights** — passenger transportation within a country.
- **International flights** — passenger transportation between countries.
- **Cargo flights** — freight transportation.

Each flight type has its own emission calculation model, capacity constraints, and punctuality criteria.

## Key Features

- Object-oriented domain model with inheritance and polymorphism.
- CSV data loading and validation.
- Support for domestic, international, and cargo flights.
- Flight-specific CO₂ emission calculations.
- Flight punctuality evaluation.
- Statistical analysis of airline operations.
- Graphical user interface.
- Unit testing.

## Statistical Analysis

The application is designed to calculate:

1. Total CO₂ emissions by flight type.
2. CO₂ emissions per passenger on passenger routes.
3. On-time performance rate by flight type.
4. Busiest airport based on departures and arrivals.
5. Average flight delay by route.
6. Additional custom operational or environmental statistic.

## Technology Stack

- **Language:** Python
- **Data format:** CSV
- **GUI:** To be specified
- **Testing:** Python unittest / pytest
- **Version control:** Git

## Project Structure

The project is organized into separate modules for domain models, data processing, statistics, graphical interface, and testing.

## Data Format

Input data is provided in CSV format with the following fields:

`flight_no,type,origin,destination,date,distance_km,load,delay_min`

Example:

```csv
flight_no,type,origin,destination,date,distance_km,load,delay_min
FL101,domestic,KBP,LWO,2026-07-01,470,142,12
FL202,international,KBP,MUC,2026-07-01,1430,168,0
CG303,cargo,KBP,FRA,2026-07-02,1520,38.5,45
```

## Emission Model

The application uses simplified emission coefficients defined by the assignment:

| Flight type | CO₂ emission factor |
|---|---:|
| Domestic | 0.15 kg per passenger-km |
| International | 0.11 kg per passenger-km |
| Cargo | 0.60 kg per tonne-km |

These coefficients are used for educational calculations and should not be interpreted as verified real-world aircraft emission measurements.

## Project Status

**In development.**

Features and documentation will be updated as the project progresses.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
