"""Command-line interface."""

import argparse
from pprint import pprint

from airline_analyzer.data.loader import load_flights
from airline_analyzer.statistics.analytics import summarize_flights


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze airline flights and estimated CO2.")
    parser.add_argument("csv_file", help="Path to the flights CSV file")
    parser.add_argument("--skip-invalid", action="store_true", help="Skip invalid CSV rows")
    args = parser.parse_args()

    loaded = load_flights(args.csv_file, skip_invalid=args.skip_invalid)
    if args.skip_invalid:
        flights, errors = loaded
        if errors:
            print("Skipped invalid rows:")
            for error in errors:
                print(f"  - {error}")
    else:
        flights = loaded

    print(f"Loaded flights: {len(flights)}")
    pprint(summarize_flights(flights), sort_dicts=False)


if __name__ == "__main__":
    main()
