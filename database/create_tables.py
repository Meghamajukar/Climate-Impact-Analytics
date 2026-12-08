from database.connection import engine
from sqlalchemy import text


def create_tables():

    with engine.begin() as connection:

        # Weather table
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS weather_data (
                id SERIAL PRIMARY KEY,
                city VARCHAR(100),
                time TIMESTAMP,
                temperature FLOAT,
                humidity FLOAT,
                feels_like FLOAT,
                wind_speed FLOAT
            )
        """))

        # Air quality table
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS air_quality_data (
                id SERIAL PRIMARY KEY,
                city VARCHAR(100),
                time TIMESTAMP,
                pm10 FLOAT,
                pm2_5 FLOAT,
                nitrogen_dioxide FLOAT,
                ozone FLOAT,
                european_aqi FLOAT
            )
        """))

        # CO2 emissions table
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS co2_emissions (
                id SERIAL PRIMARY KEY,
                country VARCHAR(100),
                year INTEGER,
                co2_emissions FLOAT
            )
        """))

    print("All database tables created successfully!")


if __name__ == "__main__":
    create_tables()
