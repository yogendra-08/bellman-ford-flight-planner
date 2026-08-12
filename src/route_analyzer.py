from bellman_ford import bellman_ford, reconstruct_path


def format_duration(minutes: int) -> str:
    """Converts total minutes into 'Xh Ym' format."""
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours}h {mins:02d}m"


def get_direct_route(graph, source: str, destination: str):
    """
    Finds the best direct flight (if any) between source and destination.
    Returns a dict with 'cheapest' and 'fastest' direct options, or None if no direct flight exists.
    """
    direct_flights = [
        edge for edge in graph.get_edges_from(source)
        if edge["destination"] == destination
    ]

    if not direct_flights:
        return None

    cheapest_direct = min(direct_flights, key=lambda e: e["price_inr"])
    fastest_direct = min(direct_flights, key=lambda e: e["duration_minutes"])

    return {
        "cheapest": cheapest_direct,
        "fastest": fastest_direct,
        "total_direct_flights": len(direct_flights),
    }


def analyze_routes(graph, source: str, destination: str) -> dict:
    """
    Full route analysis between source and destination:
    cheapest route, fastest route, direct route info, indirect route info.
    """
    if source not in graph.airports or destination not in graph.airports:
        raise ValueError(f"Both '{source}' and '{destination}' must exist in the graph.")

    if source == destination:
        raise ValueError("Source and destination must be different airports.")

    # Run Bellman-Ford for both metrics
    price_result = bellman_ford(graph, source, "price_inr")
    time_result = bellman_ford(graph, source, "duration_minutes")

    cheapest_path, cheapest_flights = reconstruct_path(price_result, source, destination)
    fastest_path, fastest_flights = reconstruct_path(time_result, source, destination)

    direct_info = get_direct_route(graph, source, destination)

    report = {
        "source": source,
        "destination": destination,
        "cheapest_route": None,
        "fastest_route": None,
        "direct_route": None,
        "indirect_available": False,
    }

    if cheapest_path:
        total_duration = sum(f["duration_minutes"] for f in cheapest_flights)
        report["cheapest_route"] = {
            "path": cheapest_path,
            "total_cost": price_result.distances[destination],
            "total_duration": total_duration,
            "total_duration_formatted": format_duration(total_duration),
            "flights": cheapest_flights,
            "is_direct": len(cheapest_path) == 2,
        }

    if fastest_path:
        total_cost = sum(f["price_inr"] for f in fastest_flights)
        report["fastest_route"] = {
            "path": fastest_path,
            "total_cost": total_cost,
            "total_duration": time_result.distances[destination],
            "total_duration_formatted": format_duration(time_result.distances[destination]),
            "flights": fastest_flights,
            "is_direct": len(fastest_path) == 2,
        }

    if direct_info:
        report["direct_route"] = {
            "cheapest_option": direct_info["cheapest"],
            "fastest_option": direct_info["fastest"],
            "total_direct_flights": direct_info["total_direct_flights"],
        }

    # Indirect is "available" if either best route found uses more than one hop
    report["indirect_available"] = (
        (cheapest_path and len(cheapest_path) > 2) or
        (fastest_path and len(fastest_path) > 2)
    )

    return report


def print_route_report(report: dict):
    """Pretty-prints a route analysis report in the project's expected output format."""
    print(f"Source: {report['source']}")
    print(f"Destination: {report['destination']}\n")

    if report["cheapest_route"]:
        r = report["cheapest_route"]
        print("Cheapest Route:")
        print(" -> ".join(r["path"]))
        print(f"Total Cost: Rs.{r['total_cost']}")
        print(f"Total Duration: {r['total_duration_formatted']}")
        print(f"Direct: {'Yes' if r['is_direct'] else 'No'}\n")
    else:
        print("Cheapest Route: UNREACHABLE\n")

    if report["fastest_route"]:
        r = report["fastest_route"]
        print("Fastest Route:")
        print(" -> ".join(r["path"]))
        print(f"Total Cost: Rs.{r['total_cost']}")
        print(f"Total Duration: {r['total_duration_formatted']}")
        print(f"Direct: {'Yes' if r['is_direct'] else 'No'}\n")
    else:
        print("Fastest Route: UNREACHABLE\n")

    if report["direct_route"]:
        d = report["direct_route"]
        print(f"Direct Flights Available: {d['total_direct_flights']}")
        print(f"  Cheapest Direct: Rs.{d['cheapest_option']['price_inr']} "
              f"({format_duration(d['cheapest_option']['duration_minutes'])}, "
              f"{d['cheapest_option']['company']})")
        print(f"  Fastest Direct: {format_duration(d['fastest_option']['duration_minutes'])} "
              f"(Rs.{d['fastest_option']['price_inr']}, "
              f"{d['fastest_option']['company']})")
    else:
        print("Direct Flights Available: None")

    print(f"\nIndirect Route Available: {'Yes' if report['indirect_available'] else 'No'}")


if __name__ == "__main__":
    from data_loader import load_flight_data
    from graph_builder import build_graph

    df = load_flight_data("data/raw/flights_in_india.csv")
    graph = build_graph(df)

    report = analyze_routes(graph, "BOM", "MAA")
    print_route_report(report)