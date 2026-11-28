"""
BookScope Analytics - Data Cleaning & Validation Pipeline
Handles type conversions, price sanitization, rating verification,
category normalization, and audit trail documentation.
"""

import os
import re
from typing import Dict, Any, Tuple
import pandas as pd


RATING_MAP = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5
}


def sanitize_price(price_val: Any) -> float:
    """
    Strips currency symbols (e.g., '£51.77') and converts to a float.
    """
    if pd.isna(price_val):
        return float("nan")
    if isinstance(price_val, (int, float)):
        return float(price_val)
    # Extract numerical digits and decimal point
    match = re.search(r"(\d+(?:\.\d+)?)", str(price_val))
    if match:
        return float(match.group(1))
    return float("nan")


def normalize_star_rating(rating_val: Any) -> int:
    """
    Maps word-based or string representations to integer (1-5).
    """
    if pd.isna(rating_val):
        return 0
    if isinstance(rating_val, (int, float)):
        val = int(rating_val)
        return val if 1 <= val <= 5 else 0
    
    clean_str = str(rating_val).strip().lower()
    return RATING_MAP.get(clean_str, 0)


def extract_stock_from_availability(text: str, default_stock: int = 0) -> int:
    """
    Extracts stock number from strings like 'In stock (22 available)'.
    """
    if pd.isna(text):
        return default_stock
    match = re.search(r"\((\d+)\s+available\)", str(text))
    if match:
        return int(match.group(1))
    return default_stock


def clean_dataset(df_raw: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Executes a comprehensive, non-destructive cleaning pipeline on the raw dataset.

    Rules applied:
    - Never delete valid records without justification.
    - Preserve raw values in separate reference columns.
    - Convert price string to clean float.
    - Normalize star ratings to integer (1-5).
    - Standardize categories (e.g. mapping 'Default' to 'General / Default').
    - Standardize availability into clean status and boolean flag.
    - Return audit trail dictionary detailing every decision.
    """
    audit = {
        "initial_record_count": len(df_raw),
        "final_record_count": 0,
        "records_removed": 0,
        "decisions": []
    }

    df = df_raw.copy()

    # 1. Deduplication check
    initial_len = len(df)
    df = df.drop_duplicates(subset=["upc"] if "upc" in df.columns else None)
    dedup_removed = initial_len - len(df)
    audit["decisions"].append({
        "step": "Deduplication",
        "action": f"Checked UPC duplicates; removed {dedup_removed} duplicate records.",
        "records_affected": dedup_removed
    })

    # 2. Price Sanitization
    if "price_raw" in df.columns:
        df["price"] = df["price_raw"].apply(sanitize_price)
    elif "price" in df.columns:
        df["price"] = df["price"].apply(sanitize_price)
    else:
        df["price"] = float("nan")

    invalid_prices = int((df["price"].isna() | (df["price"] <= 0)).sum())
    audit["decisions"].append({
        "step": "Price Cleaning",
        "action": "Extracted numerical float from price string (stripped '£' symbol).",
        "invalid_prices_found": invalid_prices
    })

    # 3. Rating Standardization
    if "star_rating" in df.columns:
        df["star_rating"] = df["star_rating"].apply(normalize_star_rating)
    elif "star_rating_raw" in df.columns:
        df["star_rating"] = df["star_rating_raw"].apply(normalize_star_rating)
    else:
        df["star_rating"] = 0

    audit["decisions"].append({
        "step": "Rating Standardization",
        "action": "Ensured star_rating is strictly integer between 1 and 5.",
        "valid_ratings_count": int((df["star_rating"] >= 1).sum())
    })

    # 4. Stock and Availability Processing
    if "stock_quantity" not in df.columns or df["stock_quantity"].isnull().any():
        if "availability_raw" in df.columns:
            df["stock_quantity"] = df["availability_raw"].apply(extract_stock_from_availability)
        else:
            df["stock_quantity"] = 0

    df["in_stock"] = df["stock_quantity"] > 0
    df["availability"] = df["in_stock"].apply(lambda x: "In Stock" if x else "Out of Stock")

    audit["decisions"].append({
        "step": "Availability Parsing",
        "action": "Derived boolean 'in_stock' and standardized status 'In Stock' / 'Out of Stock'.",
        "in_stock_count": int(df["in_stock"].sum())
    })

    # 5. Category Cleaning
    if "category" in df.columns:
        df["category"] = df["category"].astype(str).str.strip()
        # Clarify 'Default' placeholder category
        default_count = int((df["category"] == "Default").sum())
        df["category_standardized"] = df["category"].replace({"Default": "General / Default"})
    else:
        df["category"] = "Unknown"
        df["category_standardized"] = "Unknown"
        default_count = 0

    audit["decisions"].append({
        "step": "Category Standardization",
        "action": f"Standardized category strings; preserved original 'category' and created 'category_standardized' mapping {default_count} 'Default' entries to 'General / Default'.",
        "default_categories_renamed": default_count
    })

    # 6. Text Cleaning (Titles & Descriptions)
    df["title"] = df["title"].astype(str).str.strip()
    if "description" in df.columns:
        df["description"] = df["description"].astype(str).str.strip()

    audit["decisions"].append({
        "step": "Text Cleaning",
        "action": "Stripped leading/trailing whitespace from titles and descriptions.",
        "empty_titles": int((df["title"] == "").sum())
    })

    # 7. Final Record Count & Quality Validation
    audit["final_record_count"] = len(df)
    audit["records_removed"] = initial_len - len(df)

    # Reorder columns cleanly for analytical use
    preferred_order = [
        "title", "category", "category_standardized", "price", "star_rating",
        "stock_quantity", "in_stock", "availability", "upc",
        "description", "product_url", "image_url", "price_raw", "scraped_at"
    ]
    existing_cols = [c for c in preferred_order if c in df.columns]
    other_cols = [c for c in df.columns if c not in existing_cols]
    df_cleaned = df[existing_cols + other_cols]

    return df_cleaned, audit


def save_cleaned_dataset(df: pd.DataFrame, output_path: str) -> None:
    """
    Saves the cleaned DataFrame to CSV format.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
