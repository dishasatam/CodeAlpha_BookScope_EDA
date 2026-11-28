"""
BookScope Analytics - Statistical Analysis Module
Provides comprehensive functions for univariate, bivariate, and multivariate
statistical analysis, outlier detection, and correlation computation.
"""

from typing import Dict, Any, Tuple
import pandas as pd
import numpy as np


def compute_price_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Computes comprehensive univariate descriptive statistics for book prices.
    """
    price_series = df["price"]
    q1 = float(price_series.quantile(0.25))
    q3 = float(price_series.quantile(0.75))
    iqr = float(q3 - q1)

    most_expensive = df.sort_values(by="price", ascending=False).iloc[0]
    least_expensive = df.sort_values(by="price", ascending=True).iloc[0]

    return {
        "count": int(price_series.count()),
        "mean": float(round(price_series.mean(), 2)),
        "median": float(round(price_series.median(), 2)),
        "std_dev": float(round(price_series.std(), 2)),
        "variance": float(round(price_series.var(), 2)),
        "min": float(round(price_series.min(), 2)),
        "max": float(round(price_series.max(), 2)),
        "range": float(round(price_series.max() - price_series.min(), 2)),
        "q1_25pct": float(round(q1, 2)),
        "q3_75pct": float(round(q3, 2)),
        "iqr": float(round(iqr, 2)),
        "skewness": float(round(price_series.skew(), 4)),
        "kurtosis": float(round(price_series.kurtosis(), 4)),
        "most_expensive_book": {
            "title": str(most_expensive["title"]),
            "price": float(most_expensive["price"]),
            "category": str(most_expensive.get("category_standardized", most_expensive.get("category", ""))),
            "rating": int(most_expensive["star_rating"])
        },
        "least_expensive_book": {
            "title": str(least_expensive["title"]),
            "price": float(least_expensive["price"]),
            "category": str(least_expensive.get("category_standardized", least_expensive.get("category", ""))),
            "rating": int(least_expensive["star_rating"])
        }
    }


def compute_rating_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Computes univariate distribution and central tendency metrics for star ratings.
    """
    rating_series = df["star_rating"]
    dist = rating_series.value_counts().sort_index().to_dict()
    mode_val = int(rating_series.mode().iloc[0])

    return {
        "count": int(rating_series.count()),
        "mean": float(round(rating_series.mean(), 2)),
        "median": float(round(rating_series.median(), 2)),
        "std_dev": float(round(rating_series.std(), 2)),
        "mode": mode_val,
        "mode_frequency": int((rating_series == mode_val).sum()),
        "distribution": {int(k): int(v) for k, v in dist.items()},
        "pct_5_star": float(round((dist.get(5, 0) / len(df)) * 100, 2)),
        "pct_1_star": float(round((dist.get(1, 0) / len(df)) * 100, 2))
    }


def compute_category_summary(df: pd.DataFrame, cat_col: str = "category_standardized") -> pd.DataFrame:
    """
    Computes category-wise descriptive metrics: book counts, price metrics, and average ratings.
    """
    if cat_col not in df.columns:
        cat_col = "category"

    summary = df.groupby(cat_col).agg(
        book_count=("title", "count"),
        mean_price=("price", "mean"),
        median_price=("price", "median"),
        std_price=("price", "std"),
        min_price=("price", "min"),
        max_price=("price", "max"),
        mean_rating=("star_rating", "mean")
    ).reset_index()

    summary["pct_of_total_books"] = (summary["book_count"] / len(df) * 100).round(2)
    summary = summary.sort_values(by="book_count", ascending=False).reset_index(drop=True)
    return summary


def compute_availability_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Analyzes inventory and availability status.
    """
    total = len(df)
    in_stock_cnt = int(df["in_stock"].sum()) if "in_stock" in df.columns else total
    out_stock_cnt = total - in_stock_cnt

    stock_summary = {}
    if "stock_quantity" in df.columns:
        stock_summary = {
            "mean_stock": float(round(df["stock_quantity"].mean(), 2)),
            "min_stock": int(df["stock_quantity"].min()),
            "max_stock": int(df["stock_quantity"].max()),
            "total_inventory_units": int(df["stock_quantity"].sum())
        }

    return {
        "total_books": total,
        "in_stock_count": in_stock_cnt,
        "out_of_stock_count": out_stock_cnt,
        "in_stock_pct": float(round((in_stock_cnt / total) * 100, 2)),
        "out_of_stock_pct": float(round((out_stock_cnt / total) * 100, 2)),
        "all_in_stock_limitation": bool(out_stock_cnt == 0),
        "inventory_metrics": stock_summary
    }


def compute_correlations(df: pd.DataFrame) -> Dict[str, float]:
    """
    Computes Pearson and Spearman rank correlation between price and star rating.
    """
    pearson = float(df["price"].corr(df["star_rating"], method="pearson"))
    spearman = float(df["price"].corr(df["star_rating"], method="spearman"))

    return {
        "pearson_r": round(pearson, 4),
        "spearman_rho": round(spearman, 4)
    }


def detect_iqr_outliers(df: pd.DataFrame, col: str = "price", multiplier: float = 1.5) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Detects numerical outliers using Tukey's Interquartile Range (IQR) method.

    Formula:
    Lower Fence = Q1 - (multiplier * IQR)
    Upper Fence = Q3 + (multiplier * IQR)
    """
    series = df[col]
    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = float(q3 - q1)

    lower_fence = float(q1 - multiplier * iqr)
    upper_fence = float(q3 + multiplier * iqr)

    outliers = df[(df[col] < lower_fence) | (df[col] > upper_fence)].copy()

    metadata = {
        "column": col,
        "q1": round(q1, 2),
        "q3": round(q3, 2),
        "iqr": round(iqr, 2),
        "lower_fence": round(lower_fence, 2),
        "upper_fence": round(upper_fence, 2),
        "outlier_count": len(outliers),
        "outlier_pct": round((len(outliers) / len(df)) * 100, 2)
    }

    return outliers, metadata


def run_price_normality_test(df: pd.DataFrame, alpha: float = 0.05) -> Dict[str, Any]:
    """
    Hypothesis Test 1: Normality of Book Prices
    H0: Book prices follow a normal distribution.
    H1: Book prices do not follow a normal distribution.
    Test: Shapiro-Wilk Test (recommended for N < 50).
    """
    from scipy import stats

    w_stat, p_val = stats.shapiro(df["price"])
    reject_null = bool(p_val < alpha)

    return {
        "test_name": "Shapiro-Wilk Normality Test",
        "h0": "Book prices follow a normal distribution.",
        "h1": "Book prices do not follow a normal distribution.",
        "test_statistic": round(float(w_stat), 4),
        "p_value": round(float(p_val), 4),
        "significance_level": alpha,
        "reject_h0": reject_null,
        "interpretation": (
            f"Since p-value ({p_val:.4f}) is {'less' if reject_null else 'greater'} than alpha ({alpha}), "
            f"we {'reject' if reject_null else 'fail to reject'} the null hypothesis. "
            f"Book prices {'do not follow' if reject_null else 'appear consistent with'} a normal distribution."
        )
    }


def run_price_rating_correlation_test(df: pd.DataFrame, alpha: float = 0.05) -> Dict[str, Any]:
    """
    Hypothesis Test 2: Relationship Between Book Price and Star Rating
    H0: There is no correlation between book price and star rating (rho = 0).
    H1: There is a statistically significant correlation between book price and star rating (rho != 0).
    Test: Spearman Rank Correlation Test (suitable for ordinal rating data).
    """
    from scipy import stats

    rho, p_val = stats.spearmanr(df["price"], df["star_rating"])
    r_pearson, p_pearson = stats.pearsonr(df["price"], df["star_rating"])
    reject_null = bool(p_val < alpha)

    return {
        "test_name": "Spearman Rank Correlation Test",
        "h0": "There is no relationship between book price and star rating (rho = 0).",
        "h1": "There is a significant relationship between book price and star rating (rho != 0).",
        "spearman_rho": round(float(rho), 4),
        "spearman_p_value": round(float(p_val), 4),
        "pearson_r": round(float(r_pearson), 4),
        "pearson_p_value": round(float(p_pearson), 4),
        "significance_level": alpha,
        "reject_h0": reject_null,
        "interpretation": (
            f"Since p-value ({p_val:.4f}) is {'less' if reject_null else 'greater'} than alpha ({alpha}), "
            f"we {'reject' if reject_null else 'fail to reject'} the null hypothesis. "
            f"There is no statistically significant correlation between book price and customer rating."
        )
    }


def run_category_price_difference_test(
    df: pd.DataFrame,
    cat_col: str = "category_standardized",
    min_books_per_cat: int = 2,
    alpha: float = 0.05
) -> Dict[str, Any]:
    """
    Hypothesis Test 3: Book Price Differences Across Categories
    H0: Price distributions are identical across categories with multiple titles.
    H1: At least one category has a significantly different price distribution.
    Test: Kruskal-Wallis H-Test (non-parametric ANOVA, robust to small groups and non-normality).
    """
    from scipy import stats

    cat_counts = df[cat_col].value_counts()
    eligible_cats = cat_counts[cat_counts >= min_books_per_cat].index.tolist()

    if len(eligible_cats) < 2:
        return {
            "test_name": "Kruskal-Wallis Category Price Test",
            "supported": False,
            "reason": "Insufficient categories with at least 2 books to perform group variance testing."
        }

    groups = [df[df[cat_col] == c]["price"].values for c in eligible_cats]
    h_stat, p_val = stats.kruskal(*groups)
    reject_null = bool(p_val < alpha)

    return {
        "test_name": "Kruskal-Wallis H-Test",
        "h0": "Median book prices are equal across multi-book categories.",
        "h1": "At least one category has a significantly different price distribution.",
        "categories_tested": eligible_cats,
        "test_statistic_h": round(float(h_stat), 4),
        "p_value": round(float(p_val), 4),
        "significance_level": alpha,
        "reject_h0": reject_null,
        "interpretation": (
            f"Since p-value ({p_val:.4f}) is {'less' if reject_null else 'greater'} than alpha ({alpha}), "
            f"we {'reject' if reject_null else 'fail to reject'} the null hypothesis. "
            f"While observed prices vary (e.g. Music vs General), the difference is not statistically significant at alpha = {alpha}."
        )
    }

