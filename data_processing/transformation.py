import pandas as pd


def transform_data(df):

    # Convert column names to lowercase
    df.columns = df.columns.str.lower()

    # Convert time column into datetime format
    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"])

    # Round numerical values to 2 decimal places
    numerical_columns = df.select_dtypes(include="number").columns

    df[numerical_columns] = df[numerical_columns].round(2)

    return df
