"""
==========================================================
Database Configuration Utility
==========================================================

Description:
Provides SQLite database configuration for the
Chicago Crime Analytics Platform.

Author:
Yedukondalu Cheeraboina(y.cheeraboina@accenture.com)
"""

# ==========================================================
# Imports
# ==========================================================

from pathlib import Path

# ==========================================================
# Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==========================================================
# Database Directory
# ==========================================================

DATABASE_DIR = PROJECT_ROOT / "database"

DATABASE_DIR.mkdir(exist_ok=True)

# ==========================================================
# SQLite Database File
# ==========================================================

DATABASE_PATH = DATABASE_DIR / "chicago_crime_analytics.db"

# ==========================================================
# Database Path
# ==========================================================

def get_database_path():
    """
    Returns the SQLite database path.
    """
    return DATABASE_PATH


# ==========================================================
# SQLAlchemy URL
# ==========================================================

def get_database_url():
    """
    Returns SQLAlchemy SQLite connection URL.
    """
    return f"sqlite:///{DATABASE_PATH.resolve()}"