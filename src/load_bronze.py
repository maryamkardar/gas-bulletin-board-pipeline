"""Bronze layer: load raw AEMO Gas Bulletin Board CSV files into DuckDB.

Values are loaded exactly as they appear in the files (all columns as text).
Two audit columns are added: source_file and loaded_at.
Cleaning and type conversion happen later, in the silver layer.
"""
from pathlib import Path

import duckdb

RAW_DIR = Path("data/raw")
DB_PATH = "gas_pipeline.duckdb"

# table name -> raw file name
FILES = {
    "bronze_actual_flow_storage": "GasBBActualFlowStorageLast31.csv",
    "bronze_nameplate_rating": "GasBBNameplateRatingCurrent.csv",
}


def load_file(con, table, csv_path):
    """Load one CSV file into a bronze table (re-running replaces the table)."""
    con.execute(f"""
        CREATE OR REPLACE TABLE {table} AS
        SELECT * EXCLUDE (filename),
               filename AS source_file,
               current_timestamp AS loaded_at
        FROM read_csv('{csv_path.as_posix()}',
                      header = true,
                      all_varchar = true,
                      filename = true)
    """)
    rows = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    print(f"Loaded {rows} rows into {table}")


def main():
    con = duckdb.connect(DB_PATH)
    for table, file_name in FILES.items():
        csv_path = RAW_DIR / file_name
        if not csv_path.exists():
            raise SystemExit(f"Missing file: {csv_path}")
        load_file(con, table, csv_path)
    con.close()


if __name__ == "__main__":
    main()
