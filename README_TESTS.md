# SDAD Test Suite

This pytest suite validates the current backend service layer:

- `FileHandler`
- `DataFilter`
- `AuditSession`
- `DataExporter`
- End-to-end CSV load, filter, audit, and export workflow

## Installation

From the SDAD project root:

```bash
pip install -r requirements-dev.txt
```

## Project placement

```text
SDAD/
├── backend/
├── tests/
│   ├── conftest.py
│   ├── test_audit.py
│   ├── test_export.py
│   ├── test_filter.py
│   ├── test_handler.py
│   └── test_integration.py
├── pytest.ini
└── requirements-dev.txt
```

## Run the tests
On GitHub

``` bash
python -m pytest
```

Or locally

```bash
pytest -q
```

Expected result for the current source files:

```text
24 passed
```
