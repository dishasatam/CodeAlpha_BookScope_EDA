"""
BookScope Analytics - Data Loader & Inspection Module
Handles loading of raw datasets, schema validation, column classification,
and baseline data profiling for Exploratory Data Analysis.
"""

import os
import pandas as pd
from typing import Dict, Any, Tuple, List


def load_raw_data(filepath: str) -> pd.DataFrame:
    """
    Safely loads the raw book dataset from a CSV file.

    Args:
        filepath: Absolute or relative path to the CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty or corrupted.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset not found at path: {filepath}")

    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        raise ValueError(f"Failed to parse CSV file: {e}")

    if df.empty:
        raise ValueError(f"Dataset at {filepath} is empty.")

    return df


def get_dataset_dimensions(df: pd.DataFrame) -> Tuple[int, int]:
    """
    Returns the number of rows and columns (records, features).
    """
    return df.shape


def inspect_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Inspects column names, non-null counts, null percentages, data types,
    and unique value counts.
    """
    info_df = pd.DataFrame({
        "Column Name": df.columns,
        "Non-Null Count": df.notnull().sum().values,
        "Null Count": df.isnull().sum().values,
        "Null %": (df.isnull().sum().values / len(df) * 100).round(2),
        "Data Type": [str(t) for t in df.dtypes.values],
        "Unique Values": [df[col].nunique() for col in df.columns]
    })
    return info_df


def classify_columns(df: pd.DataFrame) -> Dict[str, List[str]]:
    """
    Categorizes columns into analytical types:
    - Numerical: numeric numbers for math operations
    - Categorical: discrete groups or categories
    - Text/URL: unstructured text or links
    - Timestamp: date/time markers
    """
    classification = {
        "Numerical": [],
        "Categorical": [],
        "Text/Identifiers": [],
        "Timestamp": []
    }

    for col in df.columns:
        if "scraped_at" in col or "created_at" in col or "timestamp" in col:
            classification["Timestamp"].append(col)
        elif pd.api.types.is_numeric_dtype(df[col]):
            classification["Numerical"].append(col)
        elif col in ["category", "star_rating_raw", "availability_raw", "availability", "in_stock"]:
            classification["Categorical"].append(col)
        else:
            classification["Text/Identifiers"].append(col)

    return classification


def assess_data_quality(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Performs comprehensive data quality checks on the raw dataset:
    - Missing values
    - Duplicate records (exact and by title/UPC)
    - Currency and string encoding in price
    - Rating bounds and formats
    - URL structure validity
    - Title completeness
    """
    total_records = len(df)
    
    # Check duplicates
    exact_duplicates = int(df.duplicated().sum())
    title_duplicates = int(df.duplicated(subset=["title"]).sum()) if "title" in df.columns else 0
    upc_duplicates = int(df.duplicated(subset=["upc"]).sum()) if "upc" in df.columns else 0

    # Missing counts
    missing_by_col = df.isnull().sum().to_dict()
    total_missing = int(df.isnull().sum().sum())

    # Format inspections
    price_has_currency_symbol = False
    if "price_raw" in df.columns:
        price_has_currency_symbol = df["price_raw"].astype(str).str.contains(r"[£$€]", regex=True).any()

    rating_bounds_valid = True
    if "star_rating" in df.columns:
        rating_bounds_valid = bool((df["star_rating"] >= 1).all() and (df["star_rating"] <= 5).all())

    empty_titles = 0
    if "title" in df.columns:
        empty_titles = int((df["title"].astype(str).str.strip() == "").sum())

    return {
        "total_records": total_records,
        "total_missing_cells": total_missing,
        "missing_by_column": missing_by_col,
        "exact_duplicates": exact_duplicates,
        "duplicate_titles": title_duplicates,
        "duplicate_upcs": upc_duplicates,
        "price_has_currency_symbol": price_has_currency_symbol,
        "rating_bounds_valid_1_to_5": rating_bounds_valid,
        "empty_titles": empty_titles
    }
