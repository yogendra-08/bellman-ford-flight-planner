import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from data_loader import load_flight_data
from graph_builder import build_graph
from route_analyzer import analyze_routes, print_route_report


DATA_PATH = "data/raw/flights_in_india.csv"


def print_banner():
    print("=" * 50)
    print("   BELLMAN-FORD FLIGHT PLANNER (India)")
    print("=" * 50)


def get_valid_airport(prompt: str, valid_airports: set) -> str:
    while True:
        value = input(prompt).strip().upper()
        if value in valid_airports:
            return value
        print(f"  Invalid airport code. Valid options: {', '.join(sorted(valid_airports))}")


def main():
    print_banner()
    print("\nLoading flight data, please wait...\n")

    df = load_flight_data(DATA_PATH)
    graph = build_graph(df)

    print(f"Loaded {graph.edge_count} flights across {len(graph.airports)} airports: "
          f"{', '.join(sorted(graph.airports))}\n")

    while True:
        source = get_valid_airport("Enter Source Airport Code: ", graph.airports)
        destination = get_valid_airport("Enter Destination Airport Code: ", graph.airports)

        if source == destination:
            print("  Source and destination must be different. Try again.\n")
            continue

        print()
        report = analyze_routes(graph, source, destination)
        print("-" * 50)
        print_route_report(report)
        print("-" * 50)

        again = input("\nSearch another route? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using Bellman-Ford Flight Planner. Safe travels!")
            break
        print()


if __name__ == "__main__":
    main()