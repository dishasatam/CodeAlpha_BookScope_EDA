"""
Unit tests for data loader and quality inspection module.
"""

import os
import sys
import unittest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data_loader import (
    load_raw_data,
    get_dataset_dimensions,
    inspect_columns,
    classify_columns,
    assess_data_quality,
)

RAW_DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "books_raw.csv")


class TestDataLoader(unittest.TestCase):
    """Test suite for data loading and quality assessment."""

    def setUp(self):
        self.df = load_raw_data(RAW_DATA_PATH)

    def test_load_raw_data_valid(self):
        """Verify dataset loads properly and has records."""
        self.assertIsInstance(self.df, pd.DataFrame)
        self.assertFalse(self.df.empty)
        self.assertGreaterEqual(len(self.df), 1)

    def test_dataset_dimensions(self):
        """Verify dimensions check returns (rows, cols)."""
        rows, cols = get_dataset_dimensions(self.df)
        self.assertEqual(rows, len(self.df))
        self.assertEqual(cols, len(self.df.columns))
        self.assertGreater(rows, 0)
        self.assertGreater(cols, 5)

    def test_required_columns_exist(self):
        """Verify all critical expected fields are present."""
        expected = ["title", "price_raw", "star_rating", "availability_raw", "category"]
        for col in expected:
            self.assertIn(col, self.df.columns, f"Missing required column: {col}")

    def test_inspect_columns_schema(self):
        """Verify column inspection returns complete table."""
        inspection = inspect_columns(self.df)
        self.assertEqual(len(inspection), len(self.df.columns))
        self.assertIn("Column Name", inspection.columns)
        self.assertIn("Data Type", inspection.columns)

    def test_classify_columns(self):
        """Verify column classification dictionary."""
        classification = classify_columns(self.df)
        self.assertIn("Numerical", classification)
        self.assertIn("Categorical", classification)
        self.assertIn("Text/Identifiers", classification)

    def test_assess_data_quality(self):
        """Verify data quality checks run without error."""
        quality = assess_data_quality(self.df)
        self.assertEqual(quality["total_records"], len(self.df))
        self.assertEqual(quality["exact_duplicates"], 0)
        self.assertEqual(quality["empty_titles"], 0)


if __name__ == "__main__":
    unittest.main()
