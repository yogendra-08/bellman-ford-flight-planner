# Bellman-Ford Flight Planner — Complete Project Details

## 1. Project Title
**Bellman-Ford Flight Planner** — A Graph-Based Flight Route Optimization System for Indian Domestic Airports

## 2. Objective
To design and implement a flight route planning system that models Indian domestic flights as a weighted directed graph and applies the **Bellman-Ford shortest path algorithm** to determine the cheapest and fastest routes between any two airports — including multi-hop (connecting) routes.

## 3. Problem Statement
Traditional flight search tools typically show only direct flights or a fixed set of pre-computed connections. This project treats flight search as a formal **graph shortest-path problem**, allowing:
- Discovery of cost-optimal routes, even via connections
- Discovery of time-optimal routes, even via connections
- Transparent comparison between direct and indirect options
- A foundation extensible to multi-criteria optimization in the future

## 4. Dataset

| Attribute | Detail |
|---|---|
| Name | Flights in India |
| Source | Kaggle (`dhairya903/flights-in-india`) |
| Rows | 2,907 (2,906 after cleaning) |
| Columns | Origin, Destination, Company, Departure Time, Arrival Time, Duration Time, Flight Price, Date, Cabin Class |
| Airports Covered | BOM, DEL, BLR, HYD, CCU, MAA (6 major Indian metros) |
| Airlines Covered | IndiGo, Vistara, Air India, SpiceJet, AirAsia India, Go First |

### Data Quality Issues Identified & Resolved
1. **Trailing whitespace** in `Company` and `Cabin Class` columns → stripped during cleaning.
2. **Formatted duration strings** (`"1h 55m"`) → converted to integer minutes for computation.
3. **Comma-formatted prices** (`"6,153"`) → converted to clean integers.
4. **String dates** (`DD-MM-YYYY`) → converted to proper `datetime` objects.
5. **One corrupted row** (row index 2542, malformed `Flight Price` value `"HYDMAA"` — likely a column-shift artifact) → detected programmatically and dropped, with a logged warning for transparency.

## 5. System Architecture

```
CSV Dataset
    ↓
Data Loader (cleaning, type conversion, corrupted-row handling)
    ↓
Graph Builder (directed multi-graph: airports = nodes, flights = edges)
    ↓
Bellman-Ford Engine (runs per query — once for price, once for duration)
    ↓
Route Analyzer (cheapest / fastest / direct / indirect comparison)
    ↓
CLI (main.py) — user interaction and formatted output
```

See `docs/project_flow.svg` for the visual diagram.

## 6. Graph Design

- **Representation:** Directed multi-graph using an adjacency list (`{origin: [edge, edge, ...]}`)
- **Nodes:** 6 airports (IATA codes)
- **Edges:** 2,906 individual flights — multiple parallel edges permitted between the same airport pair, since many airlines/times/prices exist for the same route
- **Edge weights:** Two independent weights per edge — `price_inr` and `duration_minutes`
- **Design rationale:** A single collapsed edge per airport pair (e.g., "always use the cheapest flight") would discard information needed for fastest-route queries, and vice versa. Keeping all flights as edges, with Bellman-Ford selecting the best parallel edge per hop during relaxation, preserves both optimization paths without duplicating the graph.

## 7. Algorithm: Bellman-Ford

- **Why Bellman-Ford (vs. Dijkstra):** Bellman-Ford was chosen deliberately as the algorithmic focus of this project. While Dijkstra is more efficient for non-negative weights, Bellman-Ford generalizes to graphs with potential negative weights and cycle detection, making it a stronger educational and extensible foundation — particularly relevant if future phases introduce weighted penalties/discounts (which could behave like negative adjustments).
- **Weight-agnostic design:** The same implementation optimizes for either `price_inr` or `duration_minutes` by parameterizing the weight key, avoiding duplicated algorithm code.
- **Parallel edge handling:** Before relaxation, the best (minimum-weight) edge for each airport pair is precomputed per query, since using a costlier parallel edge could never yield a better total path.
- **Complexity:** O(V·E) per run, where V = 6 airports and E ≤ 2,906 flights — well within real-time performance for this dataset size.
- **Negative cycle check:** Included for correctness/completeness, though not expected to trigger on this dataset (all weights are positive).

## 8. Modules Summary

| Module | Responsibility |
|---|---|
| `data_loader.py` | Reads raw CSV, cleans and type-converts all fields, drops corrupted rows |
| `graph_builder.py` | Constructs the `FlightGraph` object from cleaned data |
| `bellman_ford.py` | Core algorithm — computes shortest distances and reconstructs paths |
| `route_analyzer.py` | Builds the final cheapest/fastest/direct/indirect report |
| `main.py` | CLI entry point — user interaction loop |

## 9. Sample Output

```
Source: BOM
Destination: MAA

Cheapest Route:
BOM -> MAA
Total Cost: Rs.1888
Total Duration: 1h 50m
Direct: Yes

Fastest Route:
BOM -> MAA
Total Cost: Rs.5943
Total Duration: 1h 50m
Direct: Yes

Direct Flights Available: 219
  Cheapest Direct: Rs.1888 (1h 50m, Go First)
  Fastest Direct: 1h 50m (Rs.5943, IndiGo)

Indirect Route Available: No
```

## 10. Known Limitations (Phase 1)

- Only 6 airports are present in the dataset, so indirect (multi-hop) routes rarely outperform direct ones — the algorithm is fully functional and would show its value more clearly on a larger, sparser airport network.
- Layover feasibility (ensuring a connecting flight departs after the prior one lands, with buffer time) is **not** currently validated — indirect routes are graph-valid but not guaranteed schedule-realistic. Flagged as a Future Scope item.
- Dates are loaded but not currently used as a filtering/optimization criterion (all flights are treated as available regardless of date).

## 11. Future Scope

- GUI application
- Route visualization (interactive map, using the existing lat/long-free IATA graph as a base)
- Interactive airport selection (dropdowns/autocomplete instead of typed codes)
- Analytics dashboard (price trends, busiest routes, airline comparison)
- Layover-aware route validation (real departure/arrival time feasibility)
- Multi-criteria optimization (e.g., weighted price + duration score)

## 12. Conclusion

Phase 1 successfully delivers a working, correctly validated CLI-based flight route planner built entirely on a custom Bellman-Ford implementation, with a clean and defensively-coded data pipeline. The architecture is modular and directly extensible toward the GUI, visualization, and analytics goals outlined in the future scope.
