# Project Planning — Bellman-Ford Flight Planner

## 1. Vision
Build a flight route planning system, starting as a terminal application and evolving into a full GUI-based analytics tool, using Bellman-Ford as the core route optimization engine.

## 2. Phases & Milestones

### Phase 1 — Terminal Application (Current)
**Goal:** Working CLI tool that computes cheapest/fastest routes from real data.

| # | Task | Status |
|---|---|---|
| 1.1 | Project folder & environment setup | ✅ Done |
| 1.2 | Install dependencies (pandas, numpy, tabulate) | ✅ Done |
| 1.3 | Inspect raw dataset structure | ✅ Done |
| 1.4 | Build `data_loader.py` (cleaning pipeline) | ✅ Done |
| 1.5 | Handle corrupted/malformed rows | ✅ Done |
| 1.6 | Build `graph_builder.py` (graph construction) | ✅ Done |
| 1.7 | Implement `bellman_ford.py` (core algorithm) | ✅ Done |
| 1.8 | Build `route_analyzer.py` (report generation) | ✅ Done |
| 1.9 | Build `main.py` (CLI interface) | ✅ Done |
| 1.10 | Documentation (README, project details, planning) | ✅ Done |
| 1.11 | Architecture diagram (SVG) | ✅ Done |
| 1.12 | Unit tests for core modules | 🔲 Pending |
| 1.13 | Code review & cleanup pass | 🔲 Pending |

### Phase 2 — GUI Application
**Goal:** Replace CLI with a graphical interface (likely Streamlit or a desktop framework).

- [ ] Choose GUI framework (Streamlit recommended for speed)
- [ ] Build airport selection UI (dropdowns instead of typed codes)
- [ ] Display route results in styled cards/tables
- [ ] Add loading states for graph computation

### Phase 3 — Route Visualization
**Goal:** Show routes visually rather than as text paths.

- [ ] Add airport geographic coordinates (lat/long) to the dataset
- [ ] Render routes on a map (e.g., using Folium or Plotly)
- [ ] Highlight cheapest vs. fastest route paths differently

### Phase 4 — Analytics Dashboard
**Goal:** Surface insights beyond single-route queries.

- [ ] Busiest routes (by flight count)
- [ ] Average price/duration trends per airline
- [ ] Price distribution by cabin class
- [ ] Route price comparison across airlines

### Phase 5 — Additional Route Optimization
**Goal:** Make route planning more realistic and flexible.

- [ ] Layover-feasibility validation (real time-based connections)
- [ ] Multi-criteria optimization (weighted price + time score)
- [ ] Support for user-defined constraints (e.g., max layovers, preferred airline)
- [ ] Expand dataset beyond 6 airports if a larger dataset becomes available

## 3. Design Principles (Carried Through All Phases)
1. **Correctness first** — validate every module in isolation before integrating (as done throughout Phase 1).
2. **Defensive data handling** — never let malformed data silently corrupt results; always log and handle explicitly.
3. **Separation of concerns** — data, graph, algorithm, and presentation stay in distinct modules.
4. **Algorithm transparency** — Bellman-Ford remains hand-implemented (not outsourced to a library) to keep the project's educational core intact.

## 4. Risks / Open Questions
- Current dataset only has 6 airports — indirect routing value is hard to demonstrate until a larger dataset is used. **Decision needed:** stay with this dataset for Phase 1 completion, or supplement with more airports before Phase 2.
- Layover feasibility is currently unvalidated — should be addressed before the project is presented as "production-realistic."

## 5. Definition of Done (Phase 1)
- [x] User can input any two of the 6 supported airports and receive a full route report
- [x] Cheapest and fastest routes are both computed correctly via Bellman-Ford
- [x] Direct and indirect route availability is clearly reported
- [x] Data pipeline handles real-world messiness (corrupted rows, formatting) without crashing
- [ ] Basic unit tests exist for `data_loader`, `graph_builder`, and `bellman_ford`
