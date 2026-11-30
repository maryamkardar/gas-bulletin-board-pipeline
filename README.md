# Australian Gas Bulletin Board Pipeline

An end-to-end data engineering project that ingests public gas production,
pipeline flow and storage data from the AEMO Gas Bulletin Board, cleans it,
models it as a star schema and serves it in a dashboard.

## Data source
AEMO Gas Bulletin Board (nemweb.com.au). Raw files are not stored in this
repo.

## Architecture
Bronze (raw) -> Silver (cleaned) -> Gold (star schema) -> Power BI dashboard

## Tech stack
Python, SQL, DuckDB, Airflow, Docker, Power BI

## Getting started
1. Create and activate a virtual environment, then install dependencies:

       python -m venv .venv
       source .venv/Scripts/activate    # Windows Git Bash
       pip install -r requirements.txt

2. Download the raw data (do not open or save the files in Excel, because it
   changes date and number formats):

       curl -o data/raw/GasBBActualFlowStorageLast31.csv "https://nemweb.com.au/Reports/Current/GBB/GasBBActualFlowStorageLast31.CSV"
       curl -o data/raw/GasBBNameplateRatingCurrent.csv "https://nemweb.com.au/Reports/Current/GBB/GasBBNameplateRatingCurrent.csv"

3. Load the bronze layer into DuckDB:

       python src/load_bronze.py

## Status
- [x] Repository set up
- [x] Bronze layer: raw CSVs loaded into DuckDB
- [ ] Silver layer: cleaning and data-quality checks
- [ ] Gold layer: star schema
- [ ] Airflow orchestration
- [ ] Power BI dashboard
