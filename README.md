# Agricultural Sensor Monitor & Data Logger

A collaborative Python project designed to simulate multi-variable IoT sensor feeds, evaluate environmental thresholds, and log real-time statuses to a structured file.

## Features
* **File I/O Logging:** Automatically creates and appends timestamped system statuses directly into a structured `sensor_logs.csv` file.
* **Dynamic Threshold Evaluation:** Monitors critical temperature and moisture levels, appending real-time automated error flags to the active tracker array.
* **Clean Data Scaling:** Built using standard Python structures to handle data pipelines without relying on heavy external dependencies.

## Project Structure
* `sensoralert.py`: Core logic containing file setup, sensor feed capture, flag assessment loops, and file write calls.
* `sensor_logs.csv`: Generated output data stream logging timestamps, metrics, and flags.

## Next Steps / Future Scope
We are currently planning to migrate the core data intake pipeline from randomized mock variables to a live, multi-feature agricultural dataset sourced directly from Kaggle using `pandas`.

## How to Run
1. Clone this repository.
2. Run the monitoring script in your terminal:
   ```bash
   python snesoralert.py
   ```
