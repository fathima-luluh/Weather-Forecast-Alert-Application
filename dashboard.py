
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "outputs" / "weather_forecast.csv"
DB_FILE = BASE_DIR / "db" / "weather.db"

# Dashboard configuration
st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Weather Forecast & Alert Dashboard")
st.write("Weather forecasts, statistics, and risk alerts.")

# Load forecast data
if not CSV_FILE.exists():
    st.error("Weather forecast CSV not found. Run python main.py first.")
    st.stop()

df = pd.read_csv(CSV_FILE)

if df.empty:
    st.warning("No forecast records are available.")
    st.stop()

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Database statistics
st.header("📊 Database Statistics")

if DB_FILE.exists():
    try:
        connection = sqlite3.connect(DB_FILE)

        result = connection.execute("""
            SELECT
                COUNT(*),
                ROUND(AVG(max_temperature), 2),
                ROUND(AVG(min_temperature), 2),
                MAX(max_temperature),
                MIN(min_temperature),
                ROUND(SUM(rainfall), 2)
            FROM weather_forecast
        """).fetchone()

        connection.close()

        col1, col2, col3 = st.columns(3)

        col1.metric("Database Records", result[0])
        col2.metric("Average Maximum Temp", f"{result[1]} °C")
        col3.metric("Average Minimum Temp", f"{result[2]} °C")

        col4, col5, col6 = st.columns(3)

        col4.metric("Highest Temperature", f"{result[3]} °C")
        col5.metric("Lowest Temperature", f"{result[4]} °C")
        col6.metric("Expected Rainfall", f"{result[5]} mm")

    except sqlite3.Error as error:
        st.error(f"Database error: {error}")
else:
    st.warning("Weather database not found. Run python src/database.py.")

# Forecast table
st.header("📅 7-Day Weather Forecast")

st.dataframe(df, use_container_width=True)

# Temperature chart
st.header("🌡️ Temperature Forecast")

temperature_data = df.set_index("Date")[
    ["Max Temperature", "Min Temperature"]
]

st.line_chart(temperature_data, height=300)

# Rain probability chart
st.header("🌧️ Rain Probability")

rain_data = df.set_index("Date")[["Rain Probability"]]

st.bar_chart(rain_data, height=300)

# Rainfall chart
st.header("💧 Expected Rainfall")

rainfall_data = df.set_index("Date")[["Rainfall"]]

st.bar_chart(rainfall_data, height=300)

# Weather alerts
st.header("⚠️ Weather Risk Alerts")

max_temp = df["Max Temperature"].max()
max_rain_probability = df["Rain Probability"].max()
total_rainfall = df["Rainfall"].sum()

alerts_found = False

if max_temp >= 40:
    st.error("HIGH ALERT: Forecast temperature reaches 40°C or above.")
    alerts_found = True

if max_rain_probability >= 60:
    st.warning("RAIN ALERT: Rain probability reaches 60% or above.")
    alerts_found = True

if total_rainfall >= 50:
    st.warning("RAINFALL ALERT: Expected total rainfall reaches 50 mm or above.")
    alerts_found = True

if not alerts_found:
    st.success("NORMAL: No configured weather alerts detected.")

# Forecast summary
st.header("📝 Forecast Summary")

st.write(f"Highest forecast temperature: **{max_temp} °C**")
st.write(f"Maximum rain probability: **{max_rain_probability}%**")
st.write(f"Total expected rainfall: **{total_rainfall} mm**")

st.divider()

st.caption(
    "Data source: Open-Meteo. "
    "This is an educational project and not an official weather warning service."
)

st.caption("Weather Forecast & Alert Application | Python + SQLite + FastAPI + Streamlit")
