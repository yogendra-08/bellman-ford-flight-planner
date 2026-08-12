# ✈️ Bellman-Ford Flight Planner

**A graph-based flight route optimization system for Indian domestic airports — built using the Bellman-Ford shortest path algorithm.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Phase%201%20Complete-brightgreen)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📌 Overview

**Bellman-Ford Flight Planner** models Indian domestic flights as a directed graph — airports are **nodes**, individual flights are **edges** — and applies the **Bellman-Ford algorithm** to compute the cheapest and fastest routes between any two airports, including multi-hop (indirect) connections.

Unlike simple "direct flight lookup" tools, this project treats flight search as a genuine **shortest path problem**, capable of finding cost-optimal or time-optimal routes even when they require connecting flights.

> Built on the [Flights in India](https://www.kaggle.com/datasets/dhairya903/flights-in-india) dataset from Kaggle.

---

## 🎯 Features

- 🔍 **Cheapest route** search between any two airports
- ⚡ **Fastest route** search between any two airports
- 🛫 **Direct flight** detection with cheapest/fastest direct options
- 🔁 **Indirect (multi-hop) route** detection when a connection beats a direct flight
- 🧮 Custom **Bellman-Ford implementation** (no external graph libraries)
- 🧹 Robust data cleaning pipeline (handles corrupted rows, price/duration parsing)
- 💻 Interactive **command-line interface**

---

## 🧠 How It Works

```
Raw CSV Dataset  →  Data Cleaning  →  Graph Construction  →  Bellman-Ford  →  Route Report
```

1. **Data Loader** cleans raw flight records (prices, durations, dates, whitespace, corrupted rows)
2. **Graph Builder** converts flights into a directed multi-graph (parallel edges allowed between airport pairs)
3. **Bellman-Ford Engine** runs twice per query — once optimizing price, once optimizing duration
4. **Route Analyzer** compares direct vs. indirect options and builds a human-readable report
5. **CLI (`main.py`)** takes user input and displays the final route analysis

See [`docs/project_flow.svg`](docs/project_flow.svg) for the full architecture diagram.

---

## 📂 Project Structure

```
BellmanFordFlightPlanner/
│
├── data/
│   └── raw/
│       └── flights_in_india.csv       # Kaggle dataset
│
├── src/
│   ├── data_loader.py                 # Cleans and parses raw dataset
│   ├── graph_builder.py               # Builds the flight graph
│   ├── bellman_ford.py                # Bellman-Ford algorithm (price/duration)
│   ├── route_analyzer.py              # Route comparison & report generation
│   └── utils.py                       # Shared helpers
│
├── docs/
│   ├── PROJECT_DETAILS.md             # Full project documentation
│   ├── PLANNING.md                    # Roadmap, phases, task tracking
│   └── project_flow.svg               # Architecture diagram
│
├── output/                            # Generated results (future use)
├── tests/                             # Unit tests (future use)
├── main.py                            # CLI entry point
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone <your-repo-url>
cd BellmanFordFlightPlanner
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

You'll be prompted to enter a source and destination airport (IATA codes). The system currently supports:

**BOM** (Mumbai) · **DEL** (Delhi) · **BLR** (Bangalore) · **HYD** (Hyderabad) · **CCU** (Kolkata) · **MAA** (Chennai)

### Demo

![Bellman-Ford Flight Planner demo](https://github.com/yogendra-08/bellman-ford-flight-planner/blob/main/docs/route-demo.png)

### Example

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

---

## 🛣️ Roadmap

| Phase | Status | Description |
|---|---|---|
| Phase 1 | ✅ Complete | CLI app, data pipeline, graph, Bellman-Ford, route comparison |
| Phase 2 | 🔜 Planned | GUI application |
| Phase 3 | 🔜 Planned | Route visualization (map-based) |
| Phase 4 | 🔜 Planned | Interactive airport selection & analytics dashboard |
| Phase 5 | 🔜 Planned | Additional route optimization (multi-criteria, layover-aware) |

Full breakdown in [`docs/PLANNING.md`](docs/PLANNING.md).

---

## 🧰 Tech Stack

- **Python 3.10+**
- **Pandas** — data cleaning & processing
- **Custom Bellman-Ford** — pure Python, no graph libraries
- **CLI** — built-in `input()`/`print()` interface (Phase 1)

---

## 📊 Dataset Credit

[Flights in India — Kaggle](https://www.kaggle.com/datasets/dhairya903/flights-in-india) by Dhairya Chandra.

---

## 📄 License

This project is released under the MIT License.