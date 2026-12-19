
import json
import os
import pandas as pd

from datetime import datetime

from src.ingest import get_coordinates, fetch_weather
from src.rules import generate_alerts


def main():

    print("\n================================")
    print(" WEATHER FORECAST & ALERT SYSTEM")
    print("================================")

    city = input("\nEnter city name: ").strip()

    if not city:
        print("Please enter a valid city.")
        return

    try:

        print("\nFetching location details...")

        location = get_coordinates(city)

        print("\nFetching weather data...")

        weather = fetch_weather(
            location["latitude"],
            location["longitude"]
        )

        current = weather["current"]
        daily = weather["daily"]

        print("\n========== LOCATION ==========")
        print("City:", location["name"])
        print("Country:", location["country"])

        print("\n========== CURRENT WEATHER ==========")
        print("Temperature:", current["temperature_2m"], "°C")
        print("Feels Like:", current["apparent_temperature"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Precipitation:", current["precipitation"], "mm")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")

        print("\n========== 7-DAY FORECAST ==========")

        forecast = pd.DataFrame({
            "Date": daily["time"],
            "Max Temperature": daily["temperature_2m_max"],
            "Min Temperature": daily["temperature_2m_min"],
            "Rain Probability": daily["precipitation_probability_max"],
            "Rainfall": daily["precipitation_sum"]
        })

        print(forecast.to_string(index=False))

        print("\n========== WEATHER ALERTS ==========")

        alerts = generate_alerts(current, daily)

        for alert in alerts:
            print(
                f"{alert['severity']} - "
                f"{alert['type']}: {alert['message']}"
            )

        os.makedirs("outputs", exist_ok=True)

        forecast.to_csv(
            "outputs/weather_forecast.csv",
            index=False
        )

        with open(
            "outputs/weather_report.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump({
                "location": location,
                "current_weather": current,
                "alerts": alerts,
                "generated_at": datetime.now().isoformat()
            }, file, indent=4)

        print("\nWeather report saved successfully!")
        print("CSV: outputs/weather_forecast.csv")
        print("JSON: outputs/weather_report.json")

    except requests.RequestException as error:
        print("\nWeather API connection error:", error)

    except (ValueError, KeyError, IndexError) as error:
        print("\nData processing error:", error)

    except Exception as error:
        print("\nUnexpected error:", error)


if __name__ == "__main__":
    import requests
    main()
