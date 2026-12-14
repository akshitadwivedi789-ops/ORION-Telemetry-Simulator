# ORION — Telemetry Simulator

## Overview

ORION is a Python-based telemetry simulation and analysis application designed to explore structured data processing, persistent storage and interactive data visualisation.

The application generates synthetic flight telemetry, converts data into structured packets and stores records using both CSV and SQLite.

## Features

- Synthetic telemetry generation
- State-based simulation
- Structured telemetry modelling using Python dataclasses
- Telemetry packet serialisation and parsing
- In-memory data storage
- CSV data logging and retrieval
- SQLite database integration
- Parameterised SQL inserts
- Interactive SQL terminal
- SQL exception handling
- Matplotlib data visualisation

## Technology Stack

- Python
- SQLite
- Matplotlib
- CSV
- Python Dataclasses

## Project Structure

```text
ORION-Telemetry-Simulator/
├── simulator.py
├── telemetry.py
├── requirements.txt
├── README.md
└── .gitignore
```

- `simulator.py` — Simulation, data logging, database integration and interactive terminal.
- `telemetry.py` — Structured telemetry model and packet parser.
- `requirements.txt` — External Python dependencies.

## Data Architecture

*Data pipeline:**

Synthetic Data Generator → Telemetry Packet → Packet Parser → Telemetry Object

**Storage and analysis:**

- CSV → Matplotlib visualisation

- SQLite → Interactive SQL terminal

CSV is used for data visualisation, while SQLite provides persistent storage and interactive database querying.



## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python simulator.py
```

The CSV file and SQLite database are generated automatically.

## Terminal Commands


- `graph` — Display telemetry graphs.
- `sql` — Enter the interactive SQL terminal.
- `exit` — Exit the current terminal.

## Project Objectives

- Explore object-oriented Python development.
- Implement structured data processing.
- Experiment with CSV and relational database storage.
- Develop interactive data analysis tools.
- Visualise synthetic telemetry datasets.

## Development Status

ORION is an experimental software project focused on telemetry processing and data management.

All telemetry is synthetically generated and does not represent validated flight physics or real-world measurements.

Records accumulate across application runs. Individual simulation session separation and external packet validation are potential future improvements.