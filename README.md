
# 🌦️ Weather Forecast & Alert Application

A Python-based weather forecasting and alert application that retrieves weather data using the Open-Meteo API, analyzes forecast conditions, stores weather records in SQLite, and presents results through an interactive Streamlit dashboard and FastAPI REST API.

## 📌 Project Overview

This project demonstrates how Python can be used to build a practical weather monitoring application.

Users can enter a city name to retrieve current weather information and a 7-day forecast. The application analyzes temperature, rainfall, and precipitation probability, generates basic weather risk alerts, and stores forecast records in a SQLite database.

## ✨ Features

- Fetch weather data using the Open-Meteo API.
- Search for weather forecasts by city.
- Retrieve current weather conditions.
- Generate 7-day weather forecasts.
- Analyze maximum and minimum temperatures.
- Analyze rainfall and rain probability.
- Generate rule-based weather risk alerts.
- Store forecast records in SQLite.
- Prevent duplicate forecast dates using a unique database constraint.
- Visualize weather information using Matplotlib.
- Interactive Streamlit dashboard.
- FastAPI REST API.
- Database statistics and forecast summaries.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| Open-Meteo API | Weather data |
| SQLite | Database storage |
| FastAPI | REST API development |
| Streamlit | Interactive dashboard |
| Uvicorn | API server |

## 🏗️ Project Structure

```text
Weather-Forecast-Alert-Application/
│
├── api/
│   └── app.py
│
├── src/
│   ├── ingest.py
│   ├── rules.py
│   ├── visualization.py
│   └── database.py
│
├── data/
├── db/
│   └── weather.db
│
├── outputs/
│   ├── weather_forecast.csv
│   └── weather_report.json
│
├── images/
├── reports/
├── docs/
│
├── main.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Weather-Forecast-Alert-Application
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

### Step 1: Fetch weather data

```bash
python main.py
```

Enter a city name when prompted.

### Step 2: Save forecast records to SQLite

```bash
python src/database.py
```

### Step 3: Launch the Streamlit dashboard

```bash
streamlit run dashboard.py
```

Open:

http://localhost:8501

### Step 4: Launch the FastAPI application

```bash
python -m uvicorn api.app:app --reload
```

Open:

http://127.0.0.1:8000/docs

## 📊 Dashboard

The Streamlit dashboard provides:

- Database statistics.
- Seven-day weather forecast.
- Temperature visualization.
- Rain probability visualization.
- Expected rainfall visualization.
- Weather risk alerts.
- Forecast summary.

### Application Screenshots

#### Streamlit Weather Dashboard

![Weather Dashboard](images/dashboard.png)

#### Weather Forecast Visualization

![Weather Forecast](images/weather_forecast.png)


## 🔌 API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API home |
| `/health` | Health check |
| `/forecast` | Retrieve forecast |
| `/forecast/summary` | Forecast summary |
| `/alerts` | Weather alerts |
| `/database/forecast` | Database forecast records |
| `/database/count` | Database record count |

Interactive API documentation:

http://127.0.0.1:8000/docs

## 🗄️ Database

The application uses SQLite to store forecast information.

The `weather_forecast` table contains:

- Date
- Maximum temperature
- Minimum temperature
- Rain probability
- Rainfall
- Record creation timestamp

A unique index on the forecast date prevents duplicate dates.

## 🎯 Learning Outcomes

Through this project, I practiced:

- Python application development.
- API integration.
- Data cleaning and processing.
- Data analysis and visualization.
- SQLite database management.
- REST API development.
- Interactive dashboard development.
- Project organization and GitHub version control.

## ⚠️ Disclaimer

This is an educational project. Its weather alerts use configurable example thresholds and should not be treated as official weather warnings or a substitute for information from authorized meteorological services.

## 👨‍💻 Author

Developed as a student portfolio project to demonstrate practical Python development, data analysis, API integration, database management, and dashboard development.
