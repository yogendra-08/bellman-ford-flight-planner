class BellmanFordResult:
    """Holds the result of a Bellman-Ford run: distances, predecessors, and chosen edges."""

    def __init__(self, distances, predecessors, chosen_edges):
        self.distances = distances
        self.predecessors = predecessors
        self.chosen_edges = chosen_edges  # {(u, v): edge_data used for that hop}


def _build_best_edge_map(graph, weight_key):
    """
    For each (origin, destination) pair, find the single best edge
    (minimum weight_key) among all parallel flights.
    Returns: {origin: {destination: edge_data}}
    """
    best_edges = {}

    for origin, edge in graph.all_edges():
        destination = edge["destination"]
        weight = edge[weight_key]

        if origin not in best_edges:
            best_edges[origin] = {}

        if destination not in best_edges[origin] or weight < best_edges[origin][destination][weight_key]:
            best_edges[origin][destination] = edge

    return best_edges


def bellman_ford(graph, source: str, weight_key: str) -> BellmanFordResult:
    """
    Runs Bellman-Ford from `source` over the FlightGraph, optimizing for `weight_key`
    ("price_inr" or "duration_minutes").

    Returns a BellmanFordResult with shortest distances, predecessors, and the
    actual flight edge used for each hop.
    """
    if weight_key not in ("price_inr", "duration_minutes"):
        raise ValueError("weight_key must be 'price_inr' or 'duration_minutes'")

    airports = graph.airports
    best_edge_map = _build_best_edge_map(graph, weight_key)

    # Initialize distances
    distances = {airport: float("inf") for airport in airports}
    predecessors = {airport: None for airport in airports}
    chosen_edges = {}
    distances[source] = 0

    # Relax edges |V| - 1 times
    for _ in range(len(airports) - 1):
        updated = False
        for origin, destinations in best_edge_map.items():
            if distances[origin] == float("inf"):
                continue
            for destination, edge in destinations.items():
                weight = edge[weight_key]
                if distances[origin] + weight < distances[destination]:
                    distances[destination] = distances[origin] + weight
                    predecessors[destination] = origin
                    chosen_edges[(origin, destination)] = edge
                    updated = True
        if not updated:
            break  # Early exit if no changes (graph has converged)

    # Check for negative-weight cycles (not expected in this dataset, but kept for correctness)
    for origin, destinations in best_edge_map.items():
        if distances[origin] == float("inf"):
            continue
        for destination, edge in destinations.items():
            weight = edge[weight_key]
            if distances[origin] + weight < distances[destination]:
                raise ValueError("Negative-weight cycle detected — unexpected for this dataset.")

    return BellmanFordResult(distances, predecessors, chosen_edges)


def reconstruct_path(result: BellmanFordResult, source: str, destination: str):
    """
    Reconstructs the airport path and the flights used, from source to destination,
    using the predecessors and chosen_edges from a BellmanFordResult.

    Returns: (path_list, flights_used_list) or (None, None) if unreachable.
    """
    if result.distances.get(destination, float("inf")) == float("inf"):
        return None, None

    path = []
    flights_used = []
    current = destination

    while current is not None:
        path.append(current)
        prev = result.predecessors[current]
        if prev is not None:
            flights_used.append(result.chosen_edges[(prev, current)])
        current = prev

    path.reverse()
    flights_used.reverse()

    return path, flights_used


if __name__ == "__main__":
    from data_loader import load_flight_data
    from graph_builder import build_graph

    df = load_flight_data("data/raw/flights_in_india.csv")
    graph = build_graph(df)

    source = "BOM"

    print(f"\n===== CHEAPEST ROUTES FROM {source} =====")
    result_price = bellman_ford(graph, source, "price_inr")
    for airport in sorted(graph.airports):
        if airport == source:
            continue
        path, flights = reconstruct_path(result_price, source, airport)
        if path:
            print(f"{source} -> {airport}: Rs.{result_price.distances[airport]} via {' -> '.join(path)}")
        else:
            print(f"{source} -> {airport}: UNREACHABLE")

    print(f"\n===== FASTEST ROUTES FROM {source} =====")
    result_time = bellman_ford(graph, source, "duration_minutes")
    for airport in sorted(graph.airports):
        if airport == source:
            continue
        path, flights = reconstruct_path(result_time, source, airport)
        if path:
            print(f"{source} -> {airport}: {result_time.distances[airport]} min via {' -> '.join(path)}")
        else:
            print(f"{source} -> {airport}: UNREACHABLE")