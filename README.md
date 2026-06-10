# Data Quality Framework: KNBS Population Data

A robust data quality pipeline designed to validate and monitor KNBS population dataset integrity. This framework utilizes **dbt** for transformation and data integrity testing, complemented by **Great Expectations** for comprehensive suite-based quality checks.

## Architecture

```
┌─────────────┐    ┌───────────┐    ┌──────────┐    ┌─────────────────┐
│  Raw Data   │───▶│ Ingestion │───▶│ Postgres │───▶│ Data Quality    │
│ (CSV/Excel) │    │  (Python) │    │   (Raw)  │    │ (dbt + GE)      │
└─────────────┘    └───────────┘    └──────────┘    └─────────────────┘
```

## Project Structure

```
data-quality/
├── ingestion/              # Data loading scripts
├── dbt_project/            # Data modeling & transformation
│   ├── models/             # Staging & Marts
│   └── tests/              # Data integrity tests (SQL)
├── expectations/           # Great Expectations suites
├── alerts/                 # Automated quality alerting
├── docker-compose.yml      # PostgreSQL container config
└── README.md
```

## Features

- **Automated Validation:** Uses `dbt` tests to enforce schema and business rule constraints (e.g., non-null values, positive population counts).
- **Quality Expectations:** Validates incoming data against predefined statistical and structural suites using `Great Expectations`.
- **Alerting:** Configurable modules to notify stakeholders when quality checks fail.
- **Reproducibility:** Fully containerized PostgreSQL environment.

## Quickstart

### 1. Setup
```bash
# Start infrastructure
docker compose up -d

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Data Pipeline
```bash
# Ingest data
python ingestion/load_population.py

# Run transformations & tests
cd dbt_project && dbt run && dbt test
```

## Data Quality Tests

| Test | Description |
|------|-------------|
| `assert_no_nulls` | Ensures core metrics contain valid data |
| `assert_positive_population` | Enforces business logic: population must be >= 0 |

## License
MIT

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Ingestion |
| dbt | Data Validation/Testing |
| Great Expectations | Quality Suites |
| PostgreSQL | Storage |

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Ingestion |
| dbt | Data Validation/Testing |
| Great Expectations | Quality Suites |
| PostgreSQL | Storage |
