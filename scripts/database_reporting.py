"""
==========================================================
Chicago Crime Analytics Platform
SQLite Reporting Layer
==========================================================
"""

from pathlib import Path
import sys

from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.database_config import get_database_url

engine = create_engine(get_database_url())


def execute(query):
    with engine.begin() as conn:
        conn.execute(text(query))


print("=" * 60)
print("Creating SQLite Reporting Tables")
print("=" * 60)

# ==========================================================
# Yearly Summary
# ==========================================================

execute("""
DROP TABLE IF EXISTS crime_yearly_summary;
""")

execute("""
CREATE TABLE crime_yearly_summary AS

SELECT

    Year,

    COUNT(*) AS Crime_Count,

    SUM(CASE WHEN arrest=1 THEN 1 ELSE 0 END) AS Arrest_Count,

    ROUND(

        SUM(CASE WHEN arrest=1 THEN 1 ELSE 0 END)
        *100.0
        /COUNT(*),

        2

    ) AS Arrest_Rate

FROM crime

GROUP BY Year

ORDER BY Year;
""")

# ==========================================================
# Crime Category Summary
# ==========================================================

execute("""
DROP TABLE IF EXISTS crime_category_summary;
""")

execute("""
CREATE TABLE crime_category_summary AS

SELECT

    primary_type AS Primary_Type,

    COUNT(*) AS Crime_Count,

    ROUND(

        COUNT(*)*100.0/

        (SELECT COUNT(*) FROM crime),

        2

    ) AS Crime_Percentage

FROM crime

GROUP BY primary_type

ORDER BY Crime_Count DESC;
""")

# ==========================================================
# Arrest Summary View
# ==========================================================

execute("""
DROP VIEW IF EXISTS vw_arrest_summary;
""")

execute("""
CREATE VIEW vw_arrest_summary AS

SELECT

    Year,

    SUM(

        CASE

            WHEN arrest=1

            THEN 1

            ELSE 0

        END

    ) AS Arrest_Count

FROM crime

GROUP BY Year

ORDER BY Year;
""")

print("SQLite Reporting Layer Created Successfully")

print("=" * 60)