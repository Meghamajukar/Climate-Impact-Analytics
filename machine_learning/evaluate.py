import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from machine_learning.train_model import (
    load_weather_data,
    prepare_data
)


def evaluate_model():

    print("\n========== MODEL PERFORMANCE EVALUATION ==========")

    # Load Weather Data
    df = load_weather_data()

    df = prepare_data(df)

    # Load Trained Model
    saved_model = joblib.load("models/temperature_model.pkl")

    model = saved_model["model"]

    feature_columns = saved_model["feature_columns"]

    # Prepare Testing Data
    unique_times = sorted(df["time"].unique())

    split_time = unique_times[int(len(unique_times) * 0.8)]

    test_data = df[df["time"] >= split_time]

    X_test = test_data[feature_columns]

    y_test = test_data["next_temperature"]

    # Generate Predictions
    predictions = model.predict(X_test)

    # Calculate Performance Metrics
    mae = mean_absolute_error(y_test, predictions)

    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    r2 = r2_score(y_test, predictions)

    # Display Results
    print("\nMAE:", round(mae, 2))

    print("RMSE:", round(rmse, 2))

    print("R2 Score:", round(r2, 4))

    print("\n========== EVALUATION COMPLETED ==========")

    # Return Results for Streamlit Dashboard
    return {
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "R2 Score": round(r2, 4)
    }


if __name__ == "__main__":

    evaluate_model()
