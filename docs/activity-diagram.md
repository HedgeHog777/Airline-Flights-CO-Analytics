# UML Activity Diagram

This activity diagram describes the processing of flight records in the current Notebook workflow, from reading the CSV file to displaying the calculated statistics.

```mermaid
flowchart TD
    Start([Start]) --> Notebook["Run Notebook analysis"]
    Notebook --> Load["Call load_flights(DATA_PATH, skip_invalid=True)"]
    Load --> Open["Open CSV and check required columns"]
    Open --> Columns{"Required columns present?"}

    Columns -- No --> SchemaError["Raise ValueError: missing columns"]
    SchemaError --> EndError([Stop with error])

    Columns -- Yes --> Read["Read next CSV row"]
    Read --> HasRow{"Another row available?"}

    HasRow -- Yes --> Create["Pass row to FlightFactory.create()"]
    Create --> Type["Select flight class from type"]
    Type --> Convert["Convert date and numeric fields"]
    Convert --> Validate["Validate common fields and capacity limit"]
    Validate --> Valid{"Record valid?"}

    Valid -- Yes --> Append["Append flight object to flights"]
    Valid -- No --> RecordError["Add line-specific message to errors"]

    Append --> Read
    RecordError --> Read

    HasRow -- No --> Summary["Call summarize_flights(flights)"]
    Summary --> Iterate["Process each valid flight"]
    Iterate --> Emissions["Calculate CO₂ using co2_kg()"]
    Emissions --> Punctuality["Check punctuality using is_on_time()"]
    Punctuality --> Aggregate["Aggregate type, route, airport and delay metrics"]
    Aggregate --> More{"More flights?"}

    More -- Yes --> Iterate
    More -- No --> Custom["Calculate average load factor"]
    Custom --> Result["Return statistics dictionary"]
    Result --> Display["Display results in Notebook"]
    Display --> End([End])
```

## Activity flow notes

- The CSV schema is checked before row processing begins. A missing required column stops the loading operation.
- Each row is converted into a concrete flight object by `FlightFactory`.
- Object construction performs validation. Since the Notebook uses `skip_invalid=True`, invalid rows are recorded and processing continues with the next row.
- Only successfully created flight objects are passed to `summarize_flights()`.
- The analytics stage calculates the required statistics and the additional average load-factor statistic before returning the result to the Notebook.

## Scope

This diagram represents the implemented happy path and the relevant error branches. It does not describe internal Python library operations or the implementation details of individual validation checks.
