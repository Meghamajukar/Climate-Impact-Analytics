# ```python
from data_collection.weather_api import get_weather_data
from data_collection.air_quality_api import get_air_quality_data

from data_processing.cleaning import clean_data
from data_processing.transformation import transform_data
from data_processing.validation import validate_data

from database.insert_data import insert_data


# City Locations
CITIES = {
    "Pune": (18.5204, 73.8567),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946)
}


def process_weather_data(city, latitude, longitude):

    print(f"\nCollecting weather data for {city}...")

    df = get_weather_data(city, latitude, longitude)

    print("Validating weather data...")

    report = validate_data(
        df,
        ["City", "Time", "Temperature", "Humidity",
         "Feels_Like", "Wind_Speed"]
    )

    print(report)

    print("Cleaning weather data...")

    df = clean_data(df)

    print("Transforming weather data...")

    df = transform_data(df)

    print("Saving weather data to database...")

    insert_data(df, "weather_data")

    print(f"Weather pipeline completed for {city}!")


def process_air_quality_data(city, latitude, longitude):

    print(f"\nCollecting air quality data for {city}...")

    df = get_air_quality_data(city, latitude, longitude)

    print("Validating air quality data...")

    report = validate_data(
        df,
        ["City", "Time", "PM10", "PM2.5",
         "Nitrogen_Dioxide", "Ozone", "European_AQI"]
    )

    print(report)

    print("Cleaning air quality data...")

    df = clean_data(df)

    print("Transforming air quality data...")

    df = transform_data(df)

    print("Saving air quality data to database...")

    insert_data(df, "air_quality_data")

    print(f"Air quality pipeline completed for {city}!")


def run_etl_pipeline():

    print("\n========== CLIMATE ETL PIPELINE STARTED ==========")

    for city, coordinates in CITIES.items():

        latitude, longitude = coordinates

        process_weather_data(city, latitude, longitude)

        process_air_quality_data(city, latitude, longitude)

    print("\n========== CLIMATE ETL PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    run_etl_pipeline()
