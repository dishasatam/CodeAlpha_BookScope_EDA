"""
Unit tests for data visualization module.
"""

import os
import sys
import unittest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.visualization import (
    plot_price_distribution,
    plot_rating_distribution,
    plot_category_book_count,
    plot_category_average_price,
    plot_price_vs_rating_scatter,
    plot_price_boxplot,
    plot_category_price_boxplot,
    plot_availability_distribution,
    plot_correlation_heatmap,
    plot_top_10_expensive_books,
    generate_all_visualizations,
)

CLEAN_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "books_cleaned.csv")
FIGURES_DIR = os.path.join(os.path.dirname(__file__), "..", "reports", "figures")


class TestDataVisualization(unittest.TestCase):
    """Test suite for visualization generation."""

    def setUp(self):
        self.df = pd.read_csv(CLEAN_PATH)
        self.figures_dir = FIGURES_DIR

    def test_all_10_figures_exist_and_non_empty(self):
        """Verify all 10 figures are created and have non-zero file sizes."""
        expected_files = [
            "01_price_distribution_histogram.png",
            "02_rating_distribution_bar.png",
            "03_category_book_count_bar.png",
            "04_category_average_price_bar.png",
            "05_price_vs_rating_scatterplot.png",
            "06_book_price_boxplot.png",
            "07_category_price_boxplot.png",
            "08_availability_distribution_chart.png",
            "09_correlation_heatmap.png",
            "10_top_10_expensive_books_bar.png"
        ]
        for f in expected_files:
            p = os.path.join(self.figures_dir, f)
            self.assertTrue(os.path.exists(p), f"Missing visualization: {f}")
            self.assertGreater(os.path.getsize(p), 1000, f"File too small/empty: {f}")


if __name__ == "__main__":
    unittest.main()
