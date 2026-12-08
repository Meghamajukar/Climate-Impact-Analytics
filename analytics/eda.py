# ```python
import pandas as pd

from database.connection import engine
from sqlalchemy import text


# Weather Analysis Data
def get_weather_analysis_data(city=None):

    if city:
        query = text(
            "SELECT * FROM weather_data WHERE city = :city"
        )

        df = pd.read_sql(
            query,
            engine,
            params={"city": city}
        )

    else:
        query = "SELECT * FROM weather_data"
        df = pd.read_sql(query, engine)

    return df


# Air Quality Analysis Data
def get_air_quality_analysis_data(city=None):

    if city:
        query = text(
            "SELECT * FROM air_quality_data WHERE city = :city"
        )

        df = pd.read_sql(
            query,
            engine,
            params={"city": city}
        )

    else:
        query = "SELECT * FROM air_quality_data"
        df = pd.read_sql(query, engine)

    return df


# Weather Analysis
def analyze_weather_data():

    df = get_weather_analysis_data()

    print("\n========== WEATHER DATA ANALYSIS ==========")

    print("\nTemperature Statistics:")
    print(df["temperature"].describe())

    print("\nAverage Temperature:")
    print(df["temperature"].mean())

    print("\nMaximum Temperature:")
    print(df["temperature"].max())

    print("\nMinimum Temperature:")
    print(df["temperature"].min())

    print("\nAverage Humidity:")
    print(df["humidity"].mean())

    print("\nAverage Wind Speed:")
    print(df["wind_speed"].mean())


# Air Quality Analysis
def analyze_air_quality_data():

    df = get_air_quality_analysis_data()

    print("\n========== AIR QUALITY ANALYSIS ==========")

    print("\nPM2.5 Statistics:")
    print(df["pm2_5"].describe())

    print("\nAverage PM2.5:")
    print(df["pm2_5"].mean())

    print("\nAverage PM10:")
    print(df["pm10"].mean())

    print("\nAverage AQI:")
    print(df["european_aqi"].mean())

    print("\nMaximum AQI:")
    print(df["european_aqi"].max())

    print("\nMinimum AQI:")
    print(df["european_aqi"].min())


# CO2 Analysis Data
def get_co2_analysis_data():

    query = "SELECT * FROM co2_emissions"

    df = pd.read_sql(query, engine)

    return df


# CO2 Analysis
def analyze_co2_data():

    df = get_co2_analysis_data()

    print("\n========== CO2 EMISSIONS ANALYSIS ==========")

    print("\nCO2 Emissions Statistics:")
    print(df["co2_emissions"].describe())

    print("\nAverage CO2 Emissions:")
    print(df["co2_emissions"].mean())

    print("\nMaximum CO2 Emissions:")
    print(df["co2_emissions"].max())

    print("\nMinimum CO2 Emissions:")
    print(df["co2_emissions"].min())

    print("\nLatest CO2 Records:")
    print(df.tail(5))


# Run Complete EDA
def run_eda():

    print("\n========== CLIMATE DATA ANALYSIS STARTED ==========")

    analyze_weather_data()

    analyze_air_quality_data()

    analyze_co2_data()

    print("\n========== CLIMATE DATA ANALYSIS COMPLETED ==========")


if __name__ == "__main__":
    run_eda()
