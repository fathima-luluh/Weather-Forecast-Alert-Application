# 🌦️ Weather Forecast & Alert Application

A Python-based weather forecasting and alert application that retrieves weather data using the Open-Meteo API, analyzes forecast conditions, stores weather records in SQLite, and presents results through an interactive Streamlit dashboard and FastAPI REST API.

## 📌 Project Overview

This project demonstrates how Python can be used to build a practical weather monitoring application.

Users can enter a city name to retrieve current weather information and a 7-day forecast. The application analyzes temperature, rainfall, and precipitation probability, generates basic weather risk alerts, and stores forecast records in a SQLite database.

The application also provides an interactive dashboard for visualizing weather information and a REST API for accessing forecast data.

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
- Export weather forecasts to CSV.
- Generate weather reports in JSON format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| Open-Meteo API | Weather data retrieval |
| SQLite | Database storage |
| FastAPI | REST API development |
| Streamlit | Interactive dashboard |
| Uvicorn | API server |

## 🏗️ Project Architecture

The application follows this workflow:

```text
          User Input
              |
              v
       Enter City Name
              |
              v
      Open-Meteo API
              |
              v
       Fetch Weather Data
              |
              v
       Data Processing
              |
              v
      Weather Risk Analysis
              |
       +------+------+
       |             |
       v             v
  SQLite Database  CSV / JSON
       |             |
       +------+------+
              |
       +------+------+
       |             |
       v             v
 Streamlit       FastAPI
 Dashboard       REST API
```

## 📁 Project Structure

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
│
├── db/
│
├── outputs/
│   ├── weather_forecast.csv
│   └── weather_report.json
│
├── images/
│   ├── dashboard.png
│   └── weather_forecast.png
│
├── reports/
│
├── docs/
│
├── main.py
├── dashboard.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/fathima-luluh/Weather-Forecast-Alert-Application.git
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

## ▶️ How to Run the Application

### Step 1: Fetch weather data

```bash
python main.py
```

Enter a city name when prompted.

The application retrieves current weather conditions and a 7-day forecast.

### Step 2: Save forecast records to SQLite

```bash
python src/database.py
```

This creates or updates the weather database and saves forecast records.

### Step 3: Generate weather visualizations

```bash
python src/visualization.py
```

The generated visualization is saved in the `images/` directory.

### Step 4: Launch the Streamlit dashboard

```bash
python -m streamlit run dashboard.py
```

Open the dashboard in your browser:

http://localhost:8501

### Step 5: Launch the FastAPI application

```bash
python -m uvicorn api.app:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

**Note:** Run the dashboard and API in separate terminal windows if you want to use both simultaneously.

## 📊 Application Dashboard

The interactive Streamlit dashboard provides:

- Database statistics.
- Seven-day weather forecast.
- Maximum and minimum temperature visualization.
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

The application provides REST API endpoints through FastAPI.

| Endpoint | Description |
|---|---|
| `/` | API home |
| `/health` | Health check |
| `/forecast` | Retrieve weather forecast |
| `/forecast/summary` | Retrieve forecast summary |
| `/alerts` | Retrieve weather alerts |
| `/database/forecast` | Retrieve database forecast records |
| `/database/count` | Retrieve database record count |

### Interactive API Documentation

FastAPI provides interactive API documentation through Swagger UI.

http://127.0.0.1:8000/docs

## 🗄️ Database Management

The application uses SQLite for storing weather forecast information.

The `weather_forecast` table contains:

- Date
- Maximum temperature
- Minimum temperature
- Rain probability
- Rainfall
- Record creation timestamp

A unique index on the forecast date prevents duplicate forecast dates when records are updated.

## 📂 Generated Outputs

The application generates the following output files:

| File | Description |
|---|---|
| `weather_forecast.csv` | Weather forecast dataset |
| `weather_report.json` | Weather report in JSON format |
| `weather_forecast.png` | Weather visualization chart |
| `dashboard.png` | Streamlit dashboard screenshot |

## 🎯 Learning Outcomes

Through this project, I practiced:

- Python application development.
- Third-party API integration.
- Data collection and processing.
- Data cleaning and analysis.
- Weather data visualization.
- SQLite database management.
- REST API development using FastAPI.
- Interactive dashboard development using Streamlit.
- Application architecture and project organization.
- Git and GitHub version control.

## 🚀 Future Improvements

Potential future enhancements include:

- Add air quality monitoring.
- Add additional weather indicators.
- Support multiple saved cities.
- Implement email or notification-based weather alerts.
- Add historical weather trend analysis.
- Improve dashboard filtering and customization.
- Deploy the application to a cloud platform.

## ⚠️ Disclaimer

This is an educational project. Its weather alerts use configurable example thresholds and should not be treated as official weather warnings or a substitute for information from authorized meteorological services.

Weather information is retrieved from the Open-Meteo API and may change as new forecast data becomes available.

## 👨‍💻 Author

Developed as a student portfolio project to demonstrate practical Python development, data analysis, API integration, database management, and interactive dashboard development.

**GitHub Repository:**  
https://github.com/fathima-luluh/Weather-Forecast-Alert-Application