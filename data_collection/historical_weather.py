import requests
import pandas as pd

from datetime import date, timedelta


# City Locations
CITIES = {
    "Pune": (18.5204, 73.8567),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946)
}


# Collect Historical Weather Data
def get_historical_weather(city, latitude, longitude):

    url = "https://archive-api.open-meteo.com/v1/archive"

    end_date = date.today() - timedelta(days=5)

    start_date = end_date - timedelta(days=89)

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ],
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(
        url,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["hourly"])

    df["City"] = city

    df = df.rename(columns={
        "time": "Time",
        "temperature_2m": "Temperature",
        "relative_humidity_2m": "Humidity",
        "apparent_temperature": "Feels_Like",
        "wind_speed_10m": "Wind_Speed"
    })

    return df


# Collect Data For All Cities
def collect_all_historical_data():

    all_data = []

    for city, coordinates in CITIES.items():

        latitude, longitude = coordinates

        print(f"\nCollecting historical data for {city}...")

        df = get_historical_weather(
            city,
            latitude,
            longitude
        )

        print(f"Total records collected: {len(df)}")

        all_data.append(df)

    final_df = pd.concat(
        all_data,
        ignore_index=True
    )

    return final_df


if __name__ == "__main__":

    historical_data = collect_all_historical_data()

    print("\n========== HISTORICAL DATA COLLECTION COMPLETED ==========")

    print(historical_data.head())

    print("\nTotal Records:", len(historical_data))
