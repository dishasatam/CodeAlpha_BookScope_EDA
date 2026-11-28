"""
Unit tests for statistical analysis module.
"""

import os
import sys
import unittest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.statistical_analysis import (
    compute_price_summary,
    compute_rating_summary,
    compute_category_summary,
    compute_availability_summary,
    compute_correlations,
    detect_iqr_outliers,
    run_price_normality_test,
    run_price_rating_correlation_test,
    run_category_price_difference_test,
)

CLEAN_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "books_cleaned.csv")


class TestStatisticalAnalysis(unittest.TestCase):
    """Test suite for statistical computations."""

    def setUp(self):
        self.df = pd.read_csv(CLEAN_PATH)

    def test_price_summary(self):
        """Verify price descriptive statistics."""
        summary = compute_price_summary(self.df)
        self.assertEqual(summary["count"], 20)
        self.assertAlmostEqual(summary["mean"], 38.05, places=2)
        self.assertAlmostEqual(summary["median"], 41.38, places=2)
        self.assertAlmostEqual(summary["min"], 13.99, places=2)
        self.assertAlmostEqual(summary["max"], 57.25, places=2)
        self.assertIn("most_expensive_book", summary)
        self.assertIn("least_expensive_book", summary)

    def test_rating_summary(self):
        """Verify rating distribution and mode."""
        summary = compute_rating_summary(self.df)
        self.assertEqual(summary["count"], 20)
        self.assertAlmostEqual(summary["mean"], 2.85, places=2)
        self.assertEqual(summary["mode"], 1)
        self.assertEqual(summary["distribution"][1], 6)
        self.assertEqual(summary["distribution"][5], 4)

    def test_category_summary(self):
        """Verify category breakdown."""
        cat_df = compute_category_summary(self.df)
        self.assertEqual(len(cat_df), 13)
        self.assertEqual(cat_df.iloc[0]["category_standardized"], "Poetry")
        self.assertEqual(cat_df.iloc[0]["book_count"], 4)

    def test_availability_summary(self):
        """Verify availability metrics."""
        summary = compute_availability_summary(self.df)
        self.assertEqual(summary["in_stock_count"], 20)
        self.assertEqual(summary["out_of_stock_count"], 0)
        self.assertTrue(summary["all_in_stock_limitation"])

    def test_correlations(self):
        """Verify correlation metrics return expected values."""
        corr = compute_correlations(self.df)
        self.assertIn("pearson_r", corr)
        self.assertIn("spearman_rho", corr)
        self.assertAlmostEqual(corr["pearson_r"], -0.0759, places=2)

    def test_detect_iqr_outliers(self):
        """Verify IQR outlier detection."""
        outliers, meta = detect_iqr_outliers(self.df, "price")
        self.assertEqual(meta["outlier_count"], 0)
        self.assertEqual(len(outliers), 0)
        self.assertGreater(meta["upper_fence"], 90)

    def test_price_normality_test(self):
        """Verify Shapiro-Wilk normality hypothesis test execution."""
        res = run_price_normality_test(self.df)
        self.assertEqual(res["test_name"], "Shapiro-Wilk Normality Test")
        self.assertAlmostEqual(res["test_statistic"], 0.8705, places=2)
        self.assertTrue(res["reject_h0"])

    def test_price_rating_correlation_test(self):
        """Verify correlation hypothesis test execution."""
        res = run_price_rating_correlation_test(self.df)
        self.assertEqual(res["test_name"], "Spearman Rank Correlation Test")
        self.assertAlmostEqual(res["spearman_rho"], -0.0678, places=2)
        self.assertFalse(res["reject_h0"])

    def test_category_price_difference_test(self):
        """Verify category price difference hypothesis test execution."""
        res = run_category_price_difference_test(self.df)
        self.assertEqual(res["test_name"], "Kruskal-Wallis H-Test")
        self.assertIn("Poetry", res["categories_tested"])
        self.assertFalse(res["reject_h0"])


if __name__ == "__main__":
    unittest.main()
