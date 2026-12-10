# UML Component Diagram

This diagram presents the project architecture at module level and shows the main dependencies between the Notebook, application packages, data file, and tests.

```mermaid
flowchart TB
    CSV[("sample_flights.csv")]

    subgraph NB["Analysis interface"]
        Notebook["Jupyter Notebook<br/>notebooks/airline_analysis.ipynb"]
    end

    subgraph APP["airline_analyzer package"]
        subgraph DATA["data"]
            Loader["loader.py<br/>load_flights()"]
        end

        subgraph MODELS["models"]
            Factory["factory.py<br/>FlightFactory"]
            Base["base.py<br/>Flight (abstract)"]
            Flights["flights.py<br/>DomesticFlight<br/>InternationalFlight<br/>CargoFlight"]
        end

        subgraph STATS["statistics"]
            Analytics["analytics.py<br/>summarize_flights()"]
        end
    end

    subgraph QUALITY["Quality assurance"]
        Tests["pytest tests<br/>test_flights.py<br/>test_loader_and_analytics.py"]
    end

    Notebook -->|"loads records"| Loader
    CSV -->|"CSV input"| Loader
    Loader -->|"creates objects"| Factory
    Factory -->|"instantiates"| Flights
    Flights -.->|"inheritance"| Base
    Notebook -->|"passes valid flights"| Analytics
    Analytics -->|"uses flight methods"| Flights

    Tests -.->|"tests"| Loader
    Tests -.->|"tests"| Factory
    Tests -.->|"tests"| Base
    Tests -.->|"tests"| Flights
    Tests -.->|"tests"| Analytics
```

## Component responsibilities

| Component | Responsibility |
|---|---|
| Jupyter Notebook | User-facing analysis workflow and result presentation |
| CSV input | Stores source flight records |
| Data loader | Reads CSV rows, validates the required columns, and handles invalid records |
| Flight factory | Converts CSV records into the appropriate concrete flight class |
| Flight models | Encapsulate flight data, validation, CO₂ calculation, and punctuality rules |
| Analytics | Aggregates emissions, punctuality, airport activity, route delays, and load factor |
| Tests | Verify model behavior, loading, validation, and analytical calculations |

## Dependency overview

- The Notebook is the entry point for the current workflow.
- The loader depends on the factory to turn raw CSV records into domain objects.
- The concrete flight classes implement the common abstract `Flight` contract.
- Analytics consumes flight objects and uses their public methods; it does not parse CSV data.
- Tests exercise the individual components and their integration.

The diagram reflects the current repository layout and Notebook-first workflow.
