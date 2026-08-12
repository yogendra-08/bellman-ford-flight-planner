from collections import defaultdict
import pandas as pd


class FlightGraph:
    """
    Represents the flight network as a directed multi-graph.
    Nodes = airports (IATA codes)
    Edges = individual flights (multiple edges allowed between the same pair)
    """

    def __init__(self):
        # adjacency list: {origin: [edge_dict, edge_dict, ...]}
        self.adjacency = defaultdict(list)
        self.airports = set()
        self.edge_count = 0

    def add_edge(self, origin: str, destination: str, edge_data: dict):
        self.airports.add(origin)
        self.airports.add(destination)
        self.adjacency[origin].append(edge_data)
        self.edge_count += 1

    def get_edges_from(self, airport: str):
        """Returns all outgoing flights from a given airport."""
        return self.adjacency.get(airport, [])

    def all_edges(self):
        """Yields (origin, edge_data) for every edge in the graph."""
        for origin, edges in self.adjacency.items():
            for edge in edges:
                yield origin, edge

    def summary(self):
        print(f"Airports (nodes): {len(self.airports)} -> {sorted(self.airports)}")
        print(f"Total flights (edges): {self.edge_count}")
        for airport in sorted(self.airports):
            print(f"  {airport}: {len(self.adjacency[airport])} outgoing flights")


def build_graph(df: pd.DataFrame) -> FlightGraph:
    """
    Builds a FlightGraph from the cleaned flights DataFrame.
    """
    graph = FlightGraph()

    for _, row in df.iterrows():
        edge_data = {
            "destination": row["Destination"],
            "company": row["Company"],
            "departure_time": row["Departure Time"],
            "arrival_time": row["Arrival Time"],
            "duration_minutes": row["Duration_Minutes"],
            "price_inr": row["Price_INR"],
            "date": row["Date"],
            "cabin_class": row["Cabin Class"],
        }
        graph.add_edge(row["Origin"], row["Destination"], edge_data)

    return graph


if __name__ == "__main__":
    from data_loader import load_flight_data

    df = load_flight_data("data/raw/flights_in_india.csv")
    graph = build_graph(df)
    graph.summary()

    print("\nSample edges from BOM:")
    for edge in graph.get_edges_from("BOM")[:5]:
        print(edge)