
import pandas as pd
import matplotlib.pyplot as plt
import os


def create_weather_chart():

    file_path = "outputs/weather_forecast.csv"

    if not os.path.exists(file_path):
        print("Weather forecast CSV not found.")
        return

    df = pd.read_csv(file_path)

    plt.figure(figsize=(10, 5))

    plt.plot(
        df["Date"],
        df["Max Temperature"],
        marker="o",
        label="Maximum Temperature"
    )

    plt.plot(
        df["Date"],
        df["Min Temperature"],
        marker="o",
        label="Minimum Temperature"
    )

    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.title("7-Day Weather Forecast")

    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    os.makedirs("images", exist_ok=True)

    plt.savefig("images/weather_forecast.png")

    print("Weather chart saved successfully!")

    plt.show()


if __name__ == "__main__":
    create_weather_chart()
