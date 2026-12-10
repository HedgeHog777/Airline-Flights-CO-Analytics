# UML Sequence Diagram

The diagram shows the main Notebook workflow: loading flight records from CSV, creating validated flight objects, and calculating aggregate statistics.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant NB as Jupyter Notebook
    participant Loader as load_flights()
    participant CSV as CSV file
    participant Factory as FlightFactory
    participant Model as Concrete Flight
    participant Analytics as summarize_flights()

    User->>NB: Run analysis cells
    NB->>Loader: load_flights(DATA_PATH, skip_invalid=True)
    Loader->>CSV: Open and read rows
    CSV-->>Loader: DictReader records

    loop For each CSV row
        Loader->>Factory: create(row)
        Factory->>Factory: Read type and convert fields
        alt domestic
            Factory->>Model: Create DomesticFlight
        else international
            Factory->>Model: Create InternationalFlight
        else cargo
            Factory->>Model: Create CargoFlight
        end
        Model->>Model: Validate common fields and type-specific load limit
        alt Record is valid
            Model-->>Factory: Flight object
            Factory-->>Loader: Flight object
            Loader->>Loader: Append to flights
        else Record is invalid
            Model-->>Factory: Raise ValueError
            Factory-->>Loader: Propagate ValueError
            Loader->>Loader: Add row error to errors
        end
    end

    Loader-->>NB: (flights, errors)
    NB->>Analytics: summarize_flights(flights)

    loop For each valid flight
        Analytics->>Model: co2_kg()
        Model-->>Analytics: CO2 emissions
        Analytics->>Model: is_on_time()
        Model-->>Analytics: true / false
        Analytics->>Analytics: Aggregate route, airport, delay and type metrics
    end

    Analytics-->>NB: Statistics dictionary
    NB->>NB: Display tables and summary
    NB-->>User: Analysis results
```

## How to read it

1. **Notebook** starts the workflow and passes the CSV path to the loader.
2. **Loader** reads each row and delegates object creation to the factory.
3. **Factory** chooses a concrete class from the `type` field and converts CSV strings into the required Python values.
4. **Flight object** validates its data during construction. A valid object returns to the loader; an invalid row raises `ValueError` and, with `skip_invalid=True`, is recorded in the errors list instead of stopping the import.
5. **Analytics** receives the valid objects and calls their polymorphic `co2_kg()` and `is_on_time()` methods while calculating the summary.

> The diagram describes the current implementation. In particular, invalid rows are skipped because the Notebook calls the loader with `skip_invalid=True`; with the default `False`, the first invalid row would stop loading with an exception.
