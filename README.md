## Bulk Form Automation (Selenium + Python)

Bulk Form Automation is a web automation project that shows how a Python
automation developer can combine **Selenium** and **pandas** to submit web forms in bulk
from a CSV file. The focus is on clean structure, robust logging, and readable code.

### Features

- **CSV‑driven automation**: Records are read from `data/input.csv`.
- **Selenium-based browser automation**: The script opens a browser, fills out form fields,
  and submits them automatically.
- **Structured logging to file**:
  - Each successful submission is logged.
  - Retries and final failures are recorded with context.
  - A run summary (total, success, failure, success rate) is written at the end.
- **Retry logic** per record, returning a clear boolean result from the form submission.

### Project structure

- **`src/form_automation.py`**  
  Contains:
  - Browser initialization (`init_browser`).
  - Core automation logic (`submit_form`).
  - Logger configuration that writes to `logs/automation.log`.

- **`src/main.py`**  
  Contains:
  - The main entry point (`main` function).
  - CSV loading, iteration over records, and calls to `submit_form`.
  - Aggregation and logging of the final run summary.

- **`src/utils.py`**  
  Contains utility helpers for CSV/Excel reading and optional logging setup.

- **`data/input.csv`**  
  Example input data used to drive the automation.

- **`logs/automation.log`**  
  Output log file created at runtime with detailed information about each run.

### CSV format

The automation expects `data/input.csv` to contain at least the following columns:

- `first_name`
- `last_name`
- `email`
- `current_address`
- `permanent_address`

Each row is treated as one form submission in the automated workflow.

### Requirements

- **Python**: 3.10+  
- **Browser**: Google Chrome installed locally  
- **ChromeDriver**: a compatible `chromedriver` available on `PATH` or managed by Selenium

Python dependencies (see `requirements.txt` for exact versions):

- `selenium`
- `pandas`

### Setup

1. Clone the repository.
2. (Recommended) Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate  # on Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Prepare the input file:
   - Edit `data/input.csv` or replace it with another file using the same column names.

### Running the automation

From the project root (`bulk_form_automation`), run:

```bash
python -m src.main
```

This command:

- Opens a Chrome browser (non-headless by default).
- Submits the form once for each row in `data/input.csv`.
- Writes detailed logs to `logs/automation.log`.

### Logging

- Logging is configured in `src/form_automation.py`:
  - Logs are written to `logs/automation.log`.
  - The `logs` directory is created automatically if it does not exist.
- Information captured in the log file includes:
  - Per-record success messages.
  - Retry warnings with attempt number and exception message.
  - Final failure messages when all retries are exhausted.
  - The run summary (total records, successes, failures, success rate).

### About this project

This project showcases skills that are relevant for a **Python automation developer**:

- Designing small, focused modules for browser automation.
- Integrating Selenium with data sources such as CSV/Excel via pandas.
- Implementing structured logging and basic resiliency (retries, summaries).

It is intentionally kept compact so that the implementation and structure can be reviewed
quickly while still reflecting real-world automation practices.