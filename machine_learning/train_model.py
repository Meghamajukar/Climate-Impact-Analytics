from database.connection import engine
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor
from pathlib import Path
import joblib
import numpy as np
import pandas as pd



# Load Historical Weather Data
def load_weather_data():

    query = """
        SELECT city, time, temperature, humidity,
               feels_like, wind_speed
        FROM weather_data
        ORDER BY city, time
    """

    df = pd.read_sql(query, engine)

    return df


# Prepare Data for Machine Learning
def prepare_data(df):

    df["time"] = pd.to_datetime(df["time"])

    df = df.sort_values(["city", "time"]).copy()

    # Create Next Hour Temperature Target
    df["next_temperature"] = (
        df.groupby("city")["temperature"].shift(-1)
    )

    df["next_time"] = (
        df.groupby("city")["time"].shift(-1)
    )

    # Check that the next record is exactly one hour later
    df = df[
        df["next_time"] == df["time"] + pd.Timedelta(hours=1)
    ].copy()

    # Create Historical Temperature Features
    df["temperature_lag_1"] = df.groupby("city")["temperature"].shift(0)

    df["temperature_lag_2"] = df.groupby("city")["temperature"].shift(1)

    df["temperature_lag_3"] = df.groupby("city")["temperature"].shift(2)

    df["temperature_rolling_3"] = (
        df.groupby("city")["temperature"]
        .transform(lambda x: x.rolling(3).mean())
    )

    # Create Time Features
    df["hour"] = df["time"].dt.hour

    df["day_of_week"] = df["time"].dt.dayofweek

    df["month"] = df["time"].dt.month

    # Remove Missing Values
    df = df.dropna()

    # Convert City Names into Numerical Features
    df = pd.get_dummies(
        df,
        columns=["city"],
        dtype=int
    )

    return df


# Train Machine Learning Model
def train_model():

    print("\n========== TEMPERATURE PREDICTION MODEL ==========")

    # Load Data
    df = load_weather_data()

    print("\nTotal Weather Records:", len(df))

    # Prepare Data
    df = prepare_data(df)

    print("Records After Data Preparation:", len(df))

    if len(df) < 100:
        raise ValueError("Not enough historical data to train the model.")

    # Select Features
    feature_columns = [
        "temperature_lag_1",
        "temperature_lag_2",
        "temperature_lag_3",
        "temperature_rolling_3",
        "humidity",
        "feels_like",
        "wind_speed",
        "hour",
        "day_of_week",
        "month"
    ]

    city_columns = [
        column for column in df.columns
        if column.startswith("city_")
    ]

    feature_columns.extend(city_columns)

    X = df[feature_columns]

    y = df["next_temperature"]

    # Split Data Chronologically
    unique_times = sorted(df["time"].unique())

    split_time = unique_times[int(len(unique_times) * 0.8)]

    train_data = df[df["time"] < split_time]

    test_data = df[df["time"] >= split_time]

    X_train = train_data[feature_columns]

    X_test = test_data[feature_columns]

    y_train = train_data["next_temperature"]

    y_test = test_data["next_temperature"]

    print("\nTraining Records:", len(X_train))

    print("Testing Records:", len(X_test))

    # Create Random Forest Model
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=15,
        random_state=42
    )

    # Train Model
    print("\nTraining Machine Learning Model...")

    model.fit(X_train, y_train)

    # Make Predictions
    predictions = model.predict(X_test)

    # Evaluate Model
    mae = mean_absolute_error(y_test, predictions)

    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    r2 = r2_score(y_test, predictions)

    print("\n========== MODEL EVALUATION ==========")

    print("MAE:", round(mae, 2))

    print("RMSE:", round(rmse, 2))

    print("R2 Score:", round(r2, 4))

    # Save Trained Model
    model_folder = Path("models")

    model_folder.mkdir(exist_ok=True)

    model_path = model_folder / "temperature_model.pkl"

    joblib.dump(
        {
            "model": model,
            "feature_columns": feature_columns
        },
        model_path
    )

    print("\nModel Saved Successfully!")

    print("Location:", model_path)

    print("\n========== TRAINING COMPLETED ==========")


if __name__ == "__main__":

    train_model()
