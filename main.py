"""
===============================================================================
Project    : Chicago Crime Analytics Platform
File       : main.py

Description:
This script executes the complete Chicago Crime Analytics Pipeline.

Execution Flow
--------------
1. Load Dataset
2. Data Cleaning
3. Feature Engineering
4. Load Data into SQLite
5. Exploratory Data Analysis
6. Statistical Analysis
7. Generate SQLite Reporting Layer

Author : Yedukondalu Cheeraboina(y.cheeraboina@accenture.com)
===============================================================================
"""

# ============================================================================
# Import Required Libraries
# ============================================================================

import subprocess
import sys
import time
from pathlib import Path

# ============================================================================
# Project Configuration
# ============================================================================

PROJECT_ROOT = Path(__file__).resolve().parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# ============================================================================
# Pipeline Modules
# ============================================================================

modules = [

    "load_data.py",

    "data_cleaning.py",

    "feature_engineering.py",

    "load_to_sqlite.py",

    "exploratory_analysis.py",

    "statistical_analysis.py",

    "database_reporting.py"

]

# ============================================================================
# Execute Pipeline
# ============================================================================

def run_pipeline():

    print("=" * 80)
    print("CHICAGO CRIME ANALYTICS PLATFORM")
    print("=" * 80)

    start_time = time.time()

    successful_modules = 0

    failed_module = None

    # ------------------------------------------------------------------------

    for module in modules:

        print("\n" + "=" * 80)
        print(f"Running Module : {module}")
        print("=" * 80)

        result = subprocess.run(

            [sys.executable, module],

            cwd=SCRIPTS_DIR

        )

        if result.returncode == 0:

            successful_modules += 1

            print(f"\n✓ {module} executed successfully.")

        else:

            failed_module = module

            print(f"\n✗ Error while executing {module}")

            break

    # ------------------------------------------------------------------------

    execution_time = time.time() - start_time

    print("\n" + "=" * 80)
    print("PIPELINE EXECUTION SUMMARY")
    print("=" * 80)

    print(f"Total Modules            : {len(modules)}")
    print(f"Successful Modules       : {successful_modules}")

    if failed_module is None:

        print("Execution Status         : SUCCESS")

    else:

        print("Execution Status         : FAILED")
        print(f"Failed Module            : {failed_module}")

    print(f"Total Execution Time     : {execution_time:.2f} seconds")

    print("=" * 80)

    if failed_module is None:

        print("Chicago Crime Analytics Pipeline Completed Successfully.")

    else:

        print("Pipeline Terminated Due To Errors.")

    print("=" * 80)


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":

    run_pipeline()