# Australian Gas Bulletin Board Pipeline

An end-to-end data engineering project that ingests public gas production,
pipeline flow and storage data from the AEMO Gas Bulletin Board, cleans it,
models it as a star schema and serves it in a dashboard.

## Data source
AEMO Gas Bulletin Board (nemweb.com.au). Raw files are not stored in this
repo. See "Getting the data" below.

## Planned architecture
Bronze (raw) -> Silver (cleaned) -> Gold (star schema) -> Power BI dashboard

## Tech stack
Python, SQL, DuckDB/PostgreSQL, Airflow, Docker, Power BI

## Getting the data
(To be completed)

## Status
Work in progress: repository set up.
