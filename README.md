# Data Quality Framework — KNBS Population Data
Validates KNBS county population data with Great Expectations + dbt tests. Sends email on failure.

## Quickstart
```bash
docker-compose up -d
pip install -r requirements.txt
python ingestion/load_population.py
python expectations/suite_population.py
python expectations/checkpoints.py
dbt run && dbt test
```
