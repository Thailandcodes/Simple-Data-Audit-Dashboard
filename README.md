# SDAD - Simple Data Audit Dashboard

SDAD is a local audit dashboard that helps users review CSV and Excel asset files, filter datasets, run physical audit checks, detect users with multiple devices by model type, and export audit-ready CSV reports.

The application is designed for inventory and asset audit workflows where a user needs to compare spreadsheet records against physical scans or manually entered values.

## Features

- Upload CSV and Excel files
- Preview uploaded datasets
- View total row and column counts
- View all detected column titles
- Filter datasets by selected columns
- Filter rows by selected values
- Compare scanned or entered physical values against a selected audit column
- Identify matched values
- Identify missing values
- Identify unknown values
- Identify duplicate scanned values
- Detect users with multiple devices of the same model type
- Export filtered datasets as CSV files
- Export audit results as CSV files
- Export multiple-device reports as CSV files
- Process uploaded files locally within the active application session

## Project Structure

```text
SDAD/
│
├── backend/
│   ├── __init__.py
│   └── services/
│       ├── __init__.py
│       ├── handler.py
│       ├── filter.py
│       ├── audit.py
│       └── export.py
│
├── tests/
│
├── dashboard.py
├── desktop.py
├── main.py
├── pytest.ini
├── README.md
├── requirements.txt
├── requirements-dev.txt
└── run_SDAD.bat
```

## File Overview

### `run_SDAD.bat`

Launches the application on Windows.

### `main.py`

Starts the dashboard by calling the main Streamlit interface.

### `dashboard.py`

Controls the Streamlit user interface, including file upload, dataset preview, filtering, auditing, multiple-device detection, and export buttons.

### `desktop.py`

Provides an optional desktop-style launcher for the application.

### `backend/services/handler.py`

Handles uploaded CSV and Excel files and converts them into pandas DataFrames.

### `backend/services/filter.py`

Handles column filtering, row filtering, and unique-value selection.

### `backend/services/audit.py`

Compares expected spreadsheet values against scanned or manually entered physical values.

### `backend/services/export.py`

Converts filtered data and audit results into downloadable CSV files.

### `tests/`

Contains automated tests for the backend services and integration behavior.

### `requirements.txt`

Contains the packages required to run the application.

### `requirements-dev.txt`

Contains additional packages required for development and testing.

## Requirements

- Python 3.10 or newer
- pip
- A modern web browser

The primary packages used by SDAD are:

```text
streamlit
pandas
openpyxl
```

# Running SDAD

There are two main ways to run the project:

1. Run it directly through GitHub Codespaces.
2. Download or clone it and run it locally on your computer.

## Option 1: Run in GitHub Codespaces

Use this option when viewing the repository on GitHub and you do not want to download the project manually.

### 1. Open the Codespace

From the GitHub repository page:

1. Click the green **Code** button.
2. Select the **Codespaces** tab.
3. Click **Create codespace on main**.

GitHub will open the project in a browser-based version of VS Code.

### 2. Install the application requirements

Open the terminal inside the Codespace and run:

```bash
python -m pip install -r requirements.txt
```

### 3. Run the application

```bash
python -m streamlit run main.py
```

GitHub Codespaces should detect the Streamlit port and display an option to open the application in a browser.

If it does not open automatically, go to the **Ports** tab, locate port `8501`, and click the browser icon.

### 4. Stop the application

Return to the terminal and press:

```text
Ctrl + C
```

### 5. Run the automated tests

Install the development requirements:

```bash
python -m pip install -r requirements-dev.txt
```

Then run:

```bash
python -m pytest
```

For detailed test output:

```bash
python -m pytest -v
```

## Option 2: Download and Run Locally

Use this option when you want to run SDAD directly on your own computer.

### 1. Download the project

From the GitHub repository page:

1. Click the green **Code** button.
2. Select **Download ZIP**.
3. Extract the ZIP file.
4. Open the extracted project folder in VS Code.

You may also clone the repository if Git is installed:

```bash
git clone https://github.com/thailandcodes/simple-data-audit-dashboard.git
```

Then move into the project folder:

```bash
cd simple-data-audit-dashboard
```

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
python -m venv venv
venv\Scripts\activate
```

#### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the application requirements

```bash
python -m pip install -r requirements.txt
```

### 4. Run the browser version

```bash
python -m streamlit run main.py
```

The application should open in your default web browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

### 5. Run on Windows with the launcher

Windows users can also double-click:

```text
run_SDAD.bat
```

### 6. Run the automated tests locally

Install the development requirements:

```bash
python -m pip install -r requirements-dev.txt
```

Then run:

```bash
python -m pytest
```

For more detailed output:

```bash
python -m pytest -v
```

## How to Use

### 1. Upload a File

Upload a `.csv` or `.xlsx` file using the file uploader.

After uploading, SDAD will show:

- A preview of the original dataset
- Total row count
- Total column count
- All detected column titles

### 2. Filter the Dataset

Go to the **Filter** tab.

You can:

- Select which columns to display
- Filter rows by selecting values from a specific column
- Preview the filtered dataset
- Export the filtered dataset as a CSV file

### 3. Run an Audit

Go to the **Audit** tab.

Choose the column you want to audit, such as:

```text
Asset Tag
Serial Number
Device ID
Barcode
```

Then paste or scan physical values into the text area, one value per line.

SDAD will compare the entered values against the selected spreadsheet column and return:

- Expected count
- Scanned count
- Matched values
- Missing values
- Unknown values
- Duplicate scanned values

The audit results can be exported as a CSV file.

### 4. Detect Multiple Devices

Go to the **Multiple Devices** tab.

Select:

- A user column
- A model type column
- A minimum count

SDAD will identify users who have multiple devices or items with the same model type.

The results can be exported as a CSV file.

## Export Behavior

All exports use the browser's normal download system.

Downloaded files usually appear in the user's default Downloads folder.

Current export types include:

```text
filtered_dataset.csv
audit_report.csv
multiple_devices_report.csv
```

## Privacy and Local Use

When SDAD is downloaded and run locally, uploaded files are processed on the user's machine during the application session.

When SDAD is run inside GitHub Codespaces, uploaded files are processed within the active Codespace environment.

Users should avoid uploading confidential, restricted, or sensitive information into environments they do not control.

The application does not intentionally send uploaded data to an external service.

## Notes

- CSV files may use different text encodings. SDAD attempts to read several common encodings automatically.
- Excel files can be uploaded, but current exports are generated as CSV files.
- Closing the terminal or stopping the Streamlit process will stop the application.
- If the application does not open, run it from the terminal so error messages remain visible.
- The Windows batch launcher is intended for downloaded local copies of the project, not GitHub Codespaces.