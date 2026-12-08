# ```python
import requests
import pandas as pd


def get_air_quality_data(city="Pune", latitude=18.5204, longitude=73.8567):

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "pm10",
            "pm2_5",
            "nitrogen_dioxide",
            "ozone",
            "european_aqi"
        ]
    }

    response = requests.get(url, params=params, timeout=30)

    response.raise_for_status()

    data = response.json()

    air = data["current"]

    df = pd.DataFrame([{
        "City": city,
        "Time": air["time"],
        "PM10": air["pm10"],
        "PM2.5": air["pm2_5"],
        "Nitrogen_Dioxide": air["nitrogen_dioxide"],
        "Ozone": air["ozone"],
        "European_AQI": air["european_aqi"]
    }])

    return df
