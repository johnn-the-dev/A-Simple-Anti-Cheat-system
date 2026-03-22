# Game Telemetry & Anti-Cheat Dashboard

This is a portfolio project demonstrating a basic data pipeline for analyzing multiplayer game telemetry. It generates synthetic player logs, stores them in a local SQLite database, and provides a simple web interface to filter and visualize suspicious behavior.

## Features

* **Data Generator:** A Python script (`generator.py`) that creates simulated match logs for 10,000 players. It intentionally includes statistical anomalies representing aimbot usage, speedhacks, and toxic chat behavior.
* **Data Storage:** Uses a local SQLite database to store and query the generated telemetry.
* **Analytics Dashboard:** A Streamlit-based web application (`dashboard.py`) that connects to the database, runs SQL queries to identify flagged accounts based on set thresholds, and displays the results in tables and charts.

## Technologies Used

* Python 3
* SQLite3
* Pandas
* Streamlit

## How to Run

1. Install the required dependencies: `pip install -r requirements.txt`
2. Run the data generator to create the local database (telemetry.db): `python generator.py`
3. Start the dashboard: `streamlit run dashboard.py`
