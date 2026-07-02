"""
CSV to SQLite Converter
=======================
Converts the three Bangladesh datasets (CSV) into SQLite databases
with clean column names and correct data types.
"""

import os
import sys
import sqlite3
import pandas as pd

# Ensure terminal outputs UTF-8 encoding on Windows to prevent UnicodeEncodeError
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(BASE_DIR, "Datasets")
DATABASES_DIR = os.path.join(BASE_DIR, "databases")

os.makedirs(DATABASES_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------
def _clean_col(name: str) -> str:
    """Lowercase, strip, replace spaces/special chars with underscores."""
    return (
        name.strip()
        .lower()
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
        .replace("/", "_")
    )


def convert_csv_to_sqlite(
    csv_path: str,
    db_path: str,
    table_name: str,
    column_renames: dict | None = None,
    column_types: dict | None = None,
) -> None:
    """Read a CSV file, clean it, and write to a SQLite database."""
    print(f"\n{'='*60}")
    print(f"  Converting: {os.path.basename(csv_path)}")
    print(f"  Target DB : {os.path.basename(db_path)} → table '{table_name}'")
    print(f"{'='*60}")

    # Read CSV
    df = pd.read_csv(csv_path, encoding="utf-8")
    print(f"  Loaded {len(df):,} rows, {len(df.columns)} columns")

    # Clean column names
    df.columns = [_clean_col(c) for c in df.columns]

    # Apply explicit renames
    if column_renames:
        df.rename(columns=column_renames, inplace=True)

    # Apply type casts (best-effort)
    if column_types:
        for col, dtype in column_types.items():
            if col in df.columns:
                try:
                    df[col] = df[col].astype(dtype)
                except (ValueError, TypeError):
                    pass  # keep original type if conversion fails

    # Write to SQLite
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    print(f"  ✅ Written {len(df):,} rows to '{table_name}' table")
    print(f"  Columns: {list(df.columns)}")


# ---------------------------------------------------------------------------
# Conversions
# ---------------------------------------------------------------------------
def convert_hospitals():
    convert_csv_to_sqlite(
        csv_path=os.path.join(DATASETS_DIR, "All Bangladeshi Hospitals.csv"),
        db_path=os.path.join(DATABASES_DIR, "hospitals.db"),
        table_name="hospitals",
        column_renames={
            "id": "id",
            "name": "name",
            "name_bangla": "name_bangla",
            "code": "code",
            "agency": "agency",
            "type": "type",
            "division": "division",
            "district": "district",
            "city_corporation": "city_corporation",
            "upazila": "upazila",
            "paurasava": "paurasava",
            "union": "union_name",
            "private": "is_private",
        },
        column_types={
            "id": "int",
            "code": "int",
            "is_private": "int",
        },
    )


def convert_restaurants():
    convert_csv_to_sqlite(
        csv_path=os.path.join(DATASETS_DIR, "Bangladeshi Restaurant Data.csv"),
        db_path=os.path.join(DATABASES_DIR, "restaurants.db"),
        table_name="restaurants",
        column_renames={
            "place_id": "place_id",
            "name": "name",
            "latitude": "latitude",
            "longitude": "longitude",
            "rating": "rating",
            "number_of_reviews": "number_of_reviews",
            "affluence": "affluence",
            "address": "address",
        },
        column_types={
            "latitude": "float",
            "longitude": "float",
            "rating": "float",
            "number_of_reviews": "float",
        },
    )


def convert_institutions():
    convert_csv_to_sqlite(
        csv_path=os.path.join(DATASETS_DIR, "Institutional Information of Bangladesh.csv"),
        db_path=os.path.join(DATABASES_DIR, "institutions.db"),
        table_name="institutions",
        column_renames={
            "institute_name": "name",
            "eiin": "eiin",
            "institute_type": "institute_type",
            "division_id": "division_id",
            "division": "division",
            "district_id": "district_id",
            "district": "district",
            "thana_id": "thana_id",
            "thana": "thana",
            "union_id": "union_id",
            "union_name": "union_name",
            "mauza_id": "mauza_id",
            "mauza_name": "mauza_name",
            "area_status": "area_status",
            "geogrpycal_status": "geographical_status",
            "address": "address",
            "post": "post_office",
            "management_type": "management_type",
            "mobile": "mobile",
            "student_type": "student_type",
            "education_level": "education_level",
            "affiliation": "affiliation",
            "mpo_status": "mpo_status",
        },
        column_types={
            "eiin": "int",
            "division_id": "int",
            "district_id": "int",
            "thana_id": "int",
            "union_id": "int",
            "mauza_id": "int",
        },
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("\n🔄 Starting CSV → SQLite conversion ...\n")
    convert_hospitals()
    convert_restaurants()
    convert_institutions()
    print("\n\n✅ All databases created successfully!")
    print(f"   Location: {DATABASES_DIR}\n")


if __name__ == "__main__":
    main()
