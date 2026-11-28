"""
BookScope Analytics - Data Pipeline & Quality Test Suite
Tests dataset loading, cleaning transformations, validation constraints,
and processed data integrity.
"""

import os
import sys
import unittest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data_loader import load_raw_data
from src.data_cleaning import (
    sanitize_price,
    normalize_star_rating,
    extract_stock_from_availability,
    clean_dataset,
)

RAW_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "books_raw.csv")
CLEAN_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "books_cleaned.csv")


class TestDataCleaningPipeline(unittest.TestCase):
    """Test suite for data cleaning functions and pipeline."""

    def test_sanitize_price(self):
        """Verify price strings with symbols convert properly to floats."""
        self.assertEqual(sanitize_price("£51.77"), 51.77)
        self.assertEqual(sanitize_price("$19.99"), 19.99)
        self.assertEqual(sanitize_price("  €10.50  "), 10.50)
        self.assertEqual(sanitize_price(45.0), 45.0)
        self.assertTrue(pd.isna(sanitize_price("invalid")))

    def test_normalize_star_rating(self):
        """Verify star ratings convert properly to integers 1-5."""
        self.assertEqual(normalize_star_rating("One"), 1)
        self.assertEqual(normalize_star_rating("Three"), 3)
        self.assertEqual(normalize_star_rating("Five"), 5)
        self.assertEqual(normalize_star_rating(4), 4)
        self.assertEqual(normalize_star_rating("invalid"), 0)

    def test_extract_stock_from_availability(self):
        """Verify stock numbers extract from availability strings."""
        self.assertEqual(extract_stock_from_availability("In stock (22 available)"), 22)
        self.assertEqual(extract_stock_from_availability("In stock (1 available)"), 1)
        self.assertEqual(extract_stock_from_availability("Out of stock"), 0)

    def test_clean_dataset_execution(self):
        """Verify full cleaning pipeline retains all valid records and adds clean types."""
        df_raw = load_raw_data(RAW_PATH)
        df_clean, audit = clean_dataset(df_raw)

        # Integrity constraints
        self.assertEqual(len(df_clean), len(df_raw))
        self.assertEqual(audit["records_removed"], 0)
        self.assertIn("price", df_clean.columns)
        self.assertIn("in_stock", df_clean.columns)
        self.assertIn("category_standardized", df_clean.columns)

        # Type checks
        self.assertTrue(pd.api.types.is_float_dtype(df_clean["price"]))
        self.assertTrue(pd.api.types.is_integer_dtype(df_clean["star_rating"]))
        self.assertTrue(pd.api.types.is_bool_dtype(df_clean["in_stock"]))

        # Value bounds
        self.assertTrue((df_clean["price"] > 0).all())
        self.assertTrue((df_clean["star_rating"].between(1, 5)).all())


class TestProcessedDataIntegrity(unittest.TestCase):
    """Test suite validating the saved processed dataset file."""

    def setUp(self):
        self.assertTrue(os.path.exists(CLEAN_PATH), "Processed CSV file does not exist!")
        self.df = pd.read_csv(CLEAN_PATH)

    def test_processed_dataset_not_empty(self):
        """Verify processed file has records."""
        self.assertGreater(len(self.df), 0)

    def test_no_null_prices_or_titles(self):
        """Verify critical columns have 0 missing values."""
        self.assertEqual(self.df["title"].isnull().sum(), 0)
        self.assertEqual(self.df["price"].isnull().sum(), 0)
        self.assertEqual(self.df["star_rating"].isnull().sum(), 0)

    def test_prices_strictly_positive(self):
        """Verify prices are positive numbers."""
        self.assertTrue((self.df["price"] > 0).all())

    def test_ratings_in_valid_range(self):
        """Verify ratings are between 1 and 5."""
        self.assertTrue((self.df["star_rating"] >= 1).all() and (self.df["star_rating"] <= 5).all())


if __name__ == "__main__":
    unittest.main()
