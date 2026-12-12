"""
Reusable data cleaning functions for the Kenya Food Prices Capstone Project.
"""

import pandas as pd
import numpy as np

def clean_food_prices(df):
    """
    Clean the WFP Kenya food prices dataset.

    Parameters:
        df (pandas.DataFrame): Raw food prices dataset.

    Returns:
        cleaned_df (pandas.DataFrame): Cleaned dataset.
        cleaning_log (pandas.DataFrame): Record of cleaning actions.
    """

    cleaned_df = df.copy()

    cleaning_log = []

    # 1. Standardise column names
    cleaned_df.columns = (
        cleaned_df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    cleaning_log.append({
        "Issue": "Column names",
        "Action_Taken": "Standardised column names to lowercase.",
        "Status": "Completed"
    })

    # 2. Remove exact duplicate records
    duplicate_count = cleaned_df.duplicated().sum()

    cleaned_df = cleaned_df.drop_duplicates()

    cleaning_log.append({
        "Issue": "Duplicate records",
        "Action_Taken": f"Removed {duplicate_count} exact duplicate records.",
        "Status": "Completed"
    })

    # 3. Convert date column
    if "date" in cleaned_df.columns:
        cleaned_df["date"] = pd.to_datetime(
            cleaned_df["date"],
            errors="coerce"
        )

        cleaning_log.append({
            "Issue": "Date data type",
            "Action_Taken": "Converted date column to datetime.",
            "Status": "Completed"
        })

    # 4. Convert numeric columns
    numeric_columns = [
        "market_id",
        "latitude",
        "longitude",
        "commodity_id",
        "price",
        "usdprice"
    ]

    for column in numeric_columns:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_numeric(
                cleaned_df[column],
                errors="coerce"
            )

    cleaning_log.append({
        "Issue": "Numeric data types",
        "Action_Taken": "Converted available numeric columns to numeric types.",
        "Status": "Completed"
    })

    # 5. Standardise text columns
    text_columns = [
        "market",
        "admin1",
        "admin2",
        "category",
        "commodity",
        "unit",
        "pricetype",
        "currency"
    ]

    for column in text_columns:
        if column in cleaned_df.columns:
            cleaned_df[column] = cleaned_df[column].astype("string").str.strip()

    cleaning_log.append({
        "Issue": "Text consistency",
        "Action_Taken": "Removed leading and trailing spaces from text columns.",
        "Status": "Completed"
    })

    # 6. Retain missing location values without inventing data
    cleaning_log.append({
        "Issue": "Missing location information",
        "Action_Taken": "Retained missing location values for affected records.",
        "Status": "Retained and documented"
    })

    return cleaned_df, pd.DataFrame(cleaning_log)

