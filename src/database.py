
import sqlite3
import pandas as pd
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DB_DIR = BASE_DIR / "db"
DB_PATH = DB_DIR / "weather.db"

CSV_PATH = BASE_DIR / "outputs" / "weather_forecast.csv"


# Database connection
def get_connection():

    DB_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    return connection


# Create database table

def create_table():

    with get_connection() as connection:

        # Create table if it does not exist
        connection.execute("""
            CREATE TABLE IF NOT EXISTS weather_forecast (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                date TEXT NOT NULL,

                max_temperature REAL,

                min_temperature REAL,

                rain_probability REAL,

                rainfall REAL,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Remove duplicate dates, keeping the newest record
        connection.execute("""
            DELETE FROM weather_forecast
            WHERE id NOT IN (
                SELECT MAX(id)
                FROM weather_forecast
                GROUP BY date
            )
        """)

        # Create unique index on date
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_weather_forecast_date
            ON weather_forecast(date)
        """)

    print("Weather database table updated successfully!")
    print("Duplicate dates removed.")
    print("Unique date constraint created.")

# Save forecast data into database
def save_forecast():

    if not CSV_PATH.exists():

        print("Weather forecast CSV file not found.")

        print("Please run python main.py first.")

        return

    df = pd.read_csv(CSV_PATH)

    if df.empty:

        print("Forecast CSV file is empty.")

        return

    required_columns = [
        "Date",
        "Max Temperature",
        "Min Temperature",
        "Rain Probability",
        "Rainfall"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:

        print("Missing required CSV columns:", missing_columns)

        return

    saved_count = 0

    with get_connection() as connection:

        for _, row in df.iterrows():

            connection.execute("""

                INSERT INTO weather_forecast (

                    date,
                    max_temperature,
                    min_temperature,
                    rain_probability,
                    rainfall

                )

                VALUES (?, ?, ?, ?, ?)

                ON CONFLICT(date)

                DO UPDATE SET

                    max_temperature = excluded.max_temperature,

                    min_temperature = excluded.min_temperature,

                    rain_probability = excluded.rain_probability,

                    rainfall = excluded.rainfall,

                    created_at = CURRENT_TIMESTAMP

            """, (

                str(row["Date"]),

                float(row["Max Temperature"]),

                float(row["Min Temperature"]),

                float(row["Rain Probability"]),

                float(row["Rainfall"])

            ))

            saved_count += 1

    print(f"{saved_count} forecast records saved or updated successfully!")


# Display stored forecast records
def view_forecast():

    with get_connection() as connection:

        df = pd.read_sql_query("""

            SELECT *

            FROM weather_forecast

            ORDER BY date

        """, connection)

    print("\n========== STORED WEATHER FORECAST ==========\n")

    if df.empty:

        print("No forecast records available.")

    else:

        print(df.to_string(index=False))


# Display total database records
def count_records():

    with get_connection() as connection:

        cursor = connection.execute("""

            SELECT COUNT(*)

            FROM weather_forecast

        """)

        count = cursor.fetchone()[0]

    print("\n========== DATABASE SUMMARY ==========")

    print("Total forecast records:", count)

    print("Database location:", DB_PATH)


# Main execution
if __name__ == "__main__":

    print("\n======================================")

    print(" WEATHER DATABASE MANAGEMENT SYSTEM")

    print("======================================\n")

    create_table()

    save_forecast()

    view_forecast()

    count_records()
