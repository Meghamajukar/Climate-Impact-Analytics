import pandas as pd

from database.connection import engine

from sqlalchemy import MetaData, Table

from sqlalchemy.dialects.postgresql import insert


def insert_data(df, table_name):

    allowed_tables = [
        "weather_data",
        "air_quality_data",
        "co2_emissions"
    ]

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    # Convert column names to lowercase
    df = df.copy()
    df.columns = df.columns.str.lower()

    # Correct special column names
    df = df.rename(columns={
        "pm2.5": "pm2_5"
    })

    # Handle missing values
    df = df.astype(object).where(pd.notna(df), None)

    # Weather and Air Quality Data
    if table_name in ["weather_data", "air_quality_data"]:

        metadata = MetaData()

        table = Table(
            table_name,
            metadata,
            autoload_with=engine
        )

        records = df.to_dict(orient="records")

        if records:

            statement = insert(table).values(records)

            statement = statement.on_conflict_do_nothing(
                index_elements=["city", "time"]
            )

            with engine.begin() as connection:
                result = connection.execute(statement)

            print(
                f"{result.rowcount} new records inserted into {table_name}!"
            )

    # CO2 Emissions Data
    else:

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False
        )

        print(f"Data inserted successfully into {table_name}!")
