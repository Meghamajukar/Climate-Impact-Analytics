import pandas as pd


def clean_data(df):

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing numerical values
    for column in df.select_dtypes(include="number").columns:
        df[column] = df[column].fillna(df[column].median())

    # Handle missing text values
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].fillna("Unknown")

    return df
