import sqlite3
from fastapi import FastAPI, HTTPException
from pathlib import Path
import pandas as pd

app = FastAPI(
    title="Weather Forecast & Alert API",
    description="REST API for the Weather Forecast & Alert Application",
    version="1.0.0"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Forecast CSV location
CSV_FILE = BASE_DIR / "outputs" / "weather_forecast.csv"
DB_FILE = BASE_DIR / "db" / "weather.db"

def load_forecast():

    if not CSV_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Forecast data not found. Run python main.py first."
        )

    try:
        df = pd.read_csv(CSV_FILE)
        return df

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not read forecast data: {error}"
        )


@app.get("/")
def home():

    return {
        "message": "Weather Forecast & Alert API is running!",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@app.get("/forecast")
def get_forecast():

    df = load_forecast()

    records = df.fillna("").to_dict(orient="records")

    return {
        "total_days": len(records),
        "forecast": records
    }


@app.get("/forecast/summary")
def get_forecast_summary():

    df = load_forecast()

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="No forecast records available."
        )

    return {
        "forecast_days": len(df),
        "highest_temperature": float(
            df["Max Temperature"].max()
        ),
        "lowest_temperature": float(
            df["Min Temperature"].min()
        ),
        "maximum_rain_probability": int(
            df["Rain Probability"].max()
        ),
        "total_expected_rainfall": float(
            df["Rainfall"].sum()
        )
    }

@app.get("/alerts")
def get_weather_alerts():

    df = load_forecast()

    alerts = []

    # Check maximum forecast temperature
    highest_temp = df["Max Temperature"].max()

    if highest_temp >= 40:
        alerts.append({
            "type": "HEAT",
            "severity": "HIGH",
            "message": f"High temperature expected: {highest_temp} °C"
        })

    # Check maximum rain probability
    highest_rain = df["Rain Probability"].max()

    if highest_rain >= 60:
        alerts.append({
            "type": "RAIN",
            "severity": "MEDIUM",
            "message": f"High rain probability expected: {highest_rain}%"
        })

    # Check expected rainfall
    total_rainfall = df["Rainfall"].sum()

    if total_rainfall >= 50:
        alerts.append({
            "type": "RAINFALL",
            "severity": "MEDIUM",
            "message": f"Significant rainfall expected: {total_rainfall} mm"
        })

    if not alerts:
        alerts.append({
            "type": "NORMAL",
            "severity": "INFO",
            "message": "No configured weather alerts detected."
        })

    return {
        "total_alerts": len(alerts),
        "alerts": alerts
    }

@app.get("/database/forecast")
def get_database_forecast():

    if not DB_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Weather database not found. Run python src/database.py first."
        )

    try:
        with sqlite3.connect(DB_FILE) as connection:

            df = pd.read_sql_query(
                "SELECT * FROM weather_forecast ORDER BY date",
                connection
            )

        return {
            "total_records": len(df),
            "forecast": df.fillna("").to_dict(orient="records")
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Database error: {error}"
        )


@app.get("/database/count")
def get_database_count():

    if not DB_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Weather database not found."
        )

    try:
        with sqlite3.connect(DB_FILE) as connection:

            cursor = connection.execute(
                "SELECT COUNT(*) FROM weather_forecast"
            )

            count = cursor.fetchone()[0]

        return {
            "total_records": count,
            "database": str(DB_FILE.name)
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Database error: {error}"
        )

@app.get("/database/statistics")
def database_statistics():

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            ROUND(AVG(max_temperature), 2),
            ROUND(AVG(min_temperature), 2),
            MAX(max_temperature),
            MIN(min_temperature),
            ROUND(SUM(rainfall), 2)
        FROM weather_forecast
    """)

    result = cursor.fetchone()
    connection.close()

    return {
        "total_records": result[0],
        "average_max_temperature": result[1],
        "average_min_temperature": result[2],
        "highest_temperature": result[3],
        "lowest_temperature": result[4],
        "total_expected_rainfall": result[5]
    }