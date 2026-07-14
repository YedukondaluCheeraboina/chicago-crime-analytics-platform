"""
==============================================================
Chicago Crime Analytics Platform
Load Feature Engineered Dataset into SQLite Database
==============================================================

Description:
------------
This script loads the feature-engineered crime dataset into
the SQLite database used by the application.

Author : Yedukondalu Cheeraboina(y.cheeraboina@accenture.com)
==============================================================
"""

# ==========================================================
# Import Required Libraries
# ==========================================================

from pathlib import Path
import sys

import pandas as pd
from sqlalchemy import create_engine

# ==========================================================
# Add Project Root to Python Path
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.database_config import get_database_url


# ==========================================================
# Project Paths
# ==========================================================

DATABASE_URL = get_database_url()

DATASET_PATH = (
    PROJECT_ROOT
    / "feature_engineered_data"
    / "crime_feature_engineered.csv"
)


# ==========================================================
# Load Dataset
# ==========================================================

def load_dataset():
    """
    Reads the feature engineered dataset.
    """

    print("\nReading Feature Engineered Dataset...")

    if not DATASET_PATH.exists():

        raise FileNotFoundError(
            f"\nDataset not found:\n{DATASET_PATH}"
        )

    dataframe = pd.read_csv(DATASET_PATH)

    print("Dataset Loaded Successfully")
    print(f"Total Records : {len(dataframe)}")
    print(f"Total Columns : {len(dataframe.columns)}")

    return dataframe


# ==========================================================
# Create SQLite Connection
# ==========================================================

def create_database_engine():
    """
    Creates SQLite SQLAlchemy engine.
    """

    print("\nConnecting to SQLite Database...")

    engine = create_engine(DATABASE_URL)

    print("Connection Established Successfully")

    return engine


# ==========================================================
# Load Data into SQLite
# ==========================================================

def load_to_sqlite(dataframe, engine):
    """
    Loads dataframe into SQLite.
    """

    print("\nLoading Dataset into SQLite...")

    dataframe.to_sql(
        name="crime",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data Loaded Successfully")


# ==========================================================
# Verify Database
# ==========================================================

def verify_database(engine):
    """
    Verifies the number of records inserted.
    """

    print("\nVerifying Database...")

    query = "SELECT COUNT(*) AS total_records FROM crime"

    result = pd.read_sql(query, engine)

    print(
        f"Total Records in Database : "
        f"{result.loc[0, 'total_records']}"
    )


# ==========================================================
# Main Function
# ==========================================================

def main():

    print("=" * 60)
    print("Chicago Crime Analytics Platform")
    print("Load Data into SQLite Database")
    print("=" * 60)

    dataframe = load_dataset()

    engine = create_database_engine()

    load_to_sqlite(dataframe, engine)

    verify_database(engine)

    print("\nSQLite Database Created Successfully")

    print("=" * 60)


# ==========================================================
# Run Application
# ==========================================================

if __name__ == "__main__":
    main()