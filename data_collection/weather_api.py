# ```python
import requests
import pandas as pd


def get_weather_data(city="Pune", latitude=18.5204, longitude=73.8567):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ]
    }

    response = requests.get(url, params=params, timeout=30)

    response.raise_for_status()

    data = response.json()

    weather = data["current"]

    df = pd.DataFrame([{
        "City": city,
        "Time": weather["time"],
        "Temperature": weather["temperature_2m"],
        "Humidity": weather["relative_humidity_2m"],
        "Feels_Like": weather["apparent_temperature"],
        "Wind_Speed": weather["wind_speed_10m"]
    }])

    return df
# ```
