# UML Class Diagram

The diagram reflects the current implementation in `src/airline_analyzer/models/`.

```mermaid
classDiagram
    direction TB

    class Flight {
        <<abstract>>
        +str flight_no
        +str origin
        +str destination
        +date flight_date
        +float distance_km
        +float load
        +float delay_min
        +co2_kg() float*
        +is_on_time() bool*
        +__post_init__() None
    }

    class DomesticFlight {
        +MAX_LOAD : 180
        +CO2_FACTOR : 0.15
        +ON_TIME_LIMIT_MIN : 15
        +co2_kg() float
        +is_on_time() bool
    }

    class InternationalFlight {
        +MAX_LOAD : 220
        +CO2_FACTOR : 0.11
        +ON_TIME_LIMIT_MIN : 15
        +co2_kg() float
        +is_on_time() bool
    }

    class CargoFlight {
        +MAX_LOAD : 100
        +CO2_FACTOR : 0.60
        +ON_TIME_LIMIT_MIN : 60
        +co2_kg() float
        +is_on_time() bool
    }

    class FlightFactory {
        -_FLIGHT_TYPES : dict
        +create(record: Mapping) Flight
    }

    Flight <|-- DomesticFlight
    Flight <|-- InternationalFlight
    Flight <|-- CargoFlight

    FlightFactory ..> DomesticFlight : creates
    FlightFactory ..> InternationalFlight : creates
    FlightFactory ..> CargoFlight : creates
```

## Design notes

- `Flight` is an abstract base class containing shared flight data and common validation.
- The three concrete flight classes inherit from `Flight` and implement the emission and punctuality methods.
- `FlightFactory` selects the concrete class using the CSV record's `type` value.
- Capacity limits, emission factors, and punctuality thresholds are class-level constants on each concrete flight type.

`*` Abstract method.
