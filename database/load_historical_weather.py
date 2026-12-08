# ```python
from data_collection.historical_weather import collect_all_historical_data

from data_processing.cleaning import clean_data
from data_processing.transformation import transform_data

from database.insert_data import insert_data


# Collect Historical Weather Data
print("\nCollecting Historical Weather Data...")

df = collect_all_historical_data()


# Clean Data
print("\nCleaning Historical Data...")

df = clean_data(df)


# Transform Data
print("\nTransforming Historical Data...")

df = transform_data(df)


# Insert Data into PostgreSQL
print("\nSaving Historical Data to PostgreSQL...")

insert_data(df, "weather_data")


print("\nHistorical Weather Data Successfully Saved!")
