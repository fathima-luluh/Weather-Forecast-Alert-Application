
def generate_alerts(current, daily):

    alerts = []

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    wind = current["wind_speed_10m"]

    tomorrow_rain = daily["precipitation_probability_max"][1]

    if temperature >= 40:
        alerts.append({
            "type": "HEAT ALERT",
            "message": "Very high temperature detected.",
            "severity": "CRITICAL"
        })

    if humidity >= 85:
        alerts.append({
            "type": "HUMIDITY ALERT",
            "message": "High humidity detected.",
            "severity": "WARNING"
        })

    if wind >= 50:
        alerts.append({
            "type": "WIND ALERT",
            "message": "Strong winds detected.",
            "severity": "WARNING"
        })

    if tomorrow_rain is not None and tomorrow_rain >= 60:
        alerts.append({
            "type": "RAIN ALERT",
            "message": "High probability of rain tomorrow.",
            "severity": "WARNING"
        })

    if not alerts:
        alerts.append({
            "type": "NORMAL",
            "message": "No configured weather alerts detected.",
            "severity": "INFO"
        })

    return alerts
