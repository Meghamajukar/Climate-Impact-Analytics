import pandas as pd


def validate_data(df, required_columns):

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # Check missing values
    missing_values = df.isnull().sum()

    # Check duplicate records
    duplicate_records = df.duplicated().sum()

    report = {
        "Total_Records": len(df),
        "Missing_Values": missing_values.sum(),
        "Duplicate_Records": duplicate_records
    }

    return report
