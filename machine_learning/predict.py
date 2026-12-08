
import pandas as pd
import requests
import joblib

from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo


# City Locations
CITIES = {
    "Pune": (18.5204, 73.8567),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946)
}


# Load Trained Model
def load_model():

    model_path = Path("models/temperature_model.pkl")

    saved_model = joblib.load(model_path)

    return saved_model


# Get Latest Hourly Weather Data
def get_latest_weather(city):

    latitude, longitude = CITIES[city]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ],
        "past_days": 2,
        "forecast_days": 1,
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

    df["time"] = pd.to_datetime(df["time"])

    df = df.rename(columns={
        "temperature_2m": "temperature",
        "relative_humidity_2m": "humidity",
        "apparent_temperature": "feels_like",
        "wind_speed_10m": "wind_speed"
    })

    current_time = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).replace(tzinfo=None)

    df = df[df["time"] <= current_time]

    df = df.dropna()

    df = df.sort_values("time").tail(3)

    if len(df) < 3:
        raise ValueError("Not enough hourly weather records.")

    time_difference = df["time"].diff().dropna()

    if not all(time_difference == pd.Timedelta(hours=1)):
        raise ValueError("Hourly weather records are not consecutive.")

    return df.reset_index(drop=True)


# Predict Next Hour Temperature
def predict_temperature(city):

    print(f"\nPredicting Temperature for {city}...")

    saved_model = load_model()

    model = saved_model["model"]

    feature_columns = saved_model["feature_columns"]

    df = get_latest_weather(city)

    latest = df.iloc[-1]

    # Prepare Prediction Features
    input_data = {
        "temperature_lag_1": latest["temperature"],
        "temperature_lag_2": df.iloc[-2]["temperature"],
        "temperature_lag_3": df.iloc[-3]["temperature"],
        "temperature_rolling_3": df["temperature"].mean(),
        "humidity": latest["humidity"],
        "feels_like": latest["feels_like"],
        "wind_speed": latest["wind_speed"],
        "hour": latest["time"].hour,
        "day_of_week": latest["time"].day_of_week,
        "month": latest["time"].month
    }

    # Add City Features
    for column in feature_columns:

        if column.startswith("city_"):

            input_data[column] = int(
                column == f"city_{city}"
            )

    input_df = pd.DataFrame(
        [input_data],
        columns=feature_columns
    )

    # Make Prediction
    prediction = model.predict(input_df)

    predicted_temperature = round(
        prediction[0],
        2
    )

    next_time = latest["time"] + pd.Timedelta(hours=1)

    print("\n========== TEMPERATURE PREDICTION ==========")

    print("City:", city)

    print("Latest Hourly Temperature:", latest["temperature"], "°C")

    print("Predicted Next Hour Temperature:", predicted_temperature, "°C")

    print("Prediction Time:", next_time)

    print("\n============================================")

    return predicted_temperature


if __name__ == "__main__":

    cities = ["Pune", "Mumbai", "Delhi", "Bengaluru"]

    for city in cities:

        predict_temperature(city)
