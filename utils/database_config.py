"""
==========================================================
Database Configuration Utility
==========================================================

This module provides the SQLite database configuration
for the Chicago Crime Analytics Platform.

Author:
Yedukondalu Cheeraboina(y.cheeraboina@accenture.com)
"""

# ==========================================================
# Imports
# ==========================================================

from pathlib import Path

# ==========================================================
# Project Root Directory
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ==========================================================
# Database Folder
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
# SQLAlchemy Database URL
# ==========================================================

def get_database_url():
    """
    Returns SQLAlchemy SQLite URL.
    """
    return f"sqlite:///{DATABASE_PATH.resolve()}"