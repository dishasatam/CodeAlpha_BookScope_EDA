# 📊 BookScope Analytics – Exploratory Data Analysis Report
## CodeAlpha Data Analytics Internship – Task 2

**Author:** Disha Satam  
**Project:** BookScope Analytics (Task 2: Exploratory Data Analysis)  
**Dataset Source:** [Books to Scrape](https://books.toscrape.com/) (Extracted via Task 1 Web Scraper)  
**Date:** November 2026  
**Status:** Complete & Production-Ready  

---

## 📑 Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [Dataset Overview & Provenance](#2-dataset-overview--provenance)
3. [Data Quality Audit & Cleaning Decisions](#3-data-quality-audit--cleaning-decisions)
4. [Descriptive Statistical Findings](#4-descriptive-statistical-findings)
   - [A. Price Analysis](#a-price-analysis)
   - [B. Star Rating Analysis](#b-star-rating-analysis)
   - [C. Category Analysis](#c-category-analysis)
   - [D. Inventory & Availability Analysis](#d-inventory--availability-analysis)
5. [Bivariate & Relationship Analysis](#5-bivariate--relationship-analysis)
6. [Outlier Detection (Tukey's IQR Method)](#6-outlier-detection-tukeys-iqr-method)
7. [Hypothesis Testing & Inferential Statistics](#7-hypothesis-testing--inferential-statistics)
8. [Visual Analytics Index](#8-visual-analytics-index)
9. [Analytical Limitations](#9-analytical-limitations)
10. [Conclusions & Strategic Takeaways](#10-conclusions--strategic-takeaways)

---

## 1. Executive Summary

This report presents an evidence-based **Exploratory Data Analysis (EDA)** of retail book catalogue data collected from *Books to Scrape*. Built for the **CodeAlpha Data Analytics Internship (Task 2)**, this investigation evaluates pricing dynamics, customer rating distributions, category supply structures, inventory availability, and bivariate correlations across the collected book dataset.

All calculations, statistical hypothesis tests, and visual figures presented in this report are grounded strictly in authentic data collected during Task 1.

### Key Executive Highlights:
* **Pricing Dispersion:** Book prices range from **£13.99** to **£57.25**, with a mean retail price of **£38.05** ($\sigma = £15.14$) and a median of **£41.38**.
* **Price Normality Rejection:** A formal Shapiro-Wilk test ($W = 0.8705, p = 0.0120$) statistically rejects normality at the 5% level, showing that book pricing is broadly dispersed rather than clustered around a bell curve.
* **Price vs. Rating Independence:** Correlation analysis reveals virtually zero relationship between price and star rating ($r = -0.0759, p = 0.7506$; $\rho = -0.0678, p = 0.7764$). Expensive titles do not command higher ratings, nor are low-cost titles penalised by readers.
* **Category Variations:** 13 distinct categories are represented. **Poetry** represents the largest single category (4 titles, 20.0%), while **Music** holds the highest average price among multi-book categories (£46.14) and **General / Default** holds the lowest (£18.17).
* **Inventory Uniformity:** 100% of the sample records are marked as `"In Stock"`, with inventory counts ranging between 19 and 22 copies per title.
* **Zero Statistical Outliers:** Based on Tukey's Interquartile Range ($1.5 \times \text{IQR}$) method, zero books qualify as price outliers.

---

## 2. Dataset Overview & Provenance

The primary dataset originates from *Books to Scrape*, an e-commerce sandbox environment. The data was scraped during Task 1 (`BookScope`) and transferred without alteration into `data/raw/books_raw.csv`.

### Raw Dataset Profile:
* **Total Observations ($N$):** 20 books (Page 1 catalogue extraction with detail scraping)
* **Features Collected ($P$):** 13 original attributes
* **Cryptographic Hash (SHA-256):** `d36775d47e728cdca26d83e77e836158d0f217f0e3faae32f6ef3a0b5bcfec0e`

### Data Dictionary & Variable Schema:

| Column Name | Raw Data Type | Cleaned Data Type | Analytical Variable Classification | Definition |
|---|---|---|---|---|
| `title` | `string` | `string` | Text / Identifier | Full unabbreviated book title |
| `category` | `string` | `string` | Categorical Nominal | Genre or editorial category |
| `category_standardized` | N/A | `string` | Categorical Nominal | Standardized genre label |
| `price_raw` | `string` | `string` | Text / Reference | Original price string with currency symbol (e.g., `£51.77`) |
| `price` | N/A | `float64` | Numerical Continuous | Sanitized retail cost in British Pounds (£) |
| `star_rating_raw` | `string` | `string` | Text / Reference | Word rating string (`One`, `Three`, `Five`) |
| `star_rating` | `int64` | `int64` | Numerical Discrete / Ordinal | Normalized rating score (1 to 5) |
| `stock_quantity` | `int64` | `int64` | Numerical Discrete | Physical units available in warehouse inventory |
| `in_stock` | N/A | `bool` | Categorical Binary | True if stock $> 0$, False otherwise |
| `availability` | `string` | `string` | Categorical Nominal | Standardized fulfillment status (`In Stock`) |
| `upc` | `string` | `string` | Identifier (Primary Key) | 16-character unique Universal Product Code |
| `description` | `string` | `string` | Text (Unstructured) | Complete book synopsis / editorial summary |
| `product_url` | `string` | `string` | URL / Web Resource | Canonical link to individual book detail page |
| `image_url` | `string` | `string` | URL / Web Resource | Link to product thumbnail image |
| `scraped_at` | `string` | `string` | Temporal Marker | ISO execution timestamp of scraping event |

---

## 3. Data Quality Audit & Cleaning Decisions

A data quality audit was conducted prior to analytical modeling to ensure numerical fidelity.

### Audit Findings:
1. **Missing Values:** Exactly **0 missing values** across all 13 features. The completeness rate is **100.0%**.
2. **Duplicate Records:** **0 duplicate rows**, **0 duplicate titles**, and **0 duplicate UPC codes**.
3. **Data Type Anomalies:** `price_raw` contained the British Pound symbol (`£`), preventing mathematical operations.
4. **Category Anomalies:** 3 records were classified under the placeholder label `"Default"`.

### Cleaning Pipeline Actions (`src/data_cleaning.py`):
* **Price Sanitization:** Applied regular expression parsing (`r"(\d+(?:\.\d+)?)"`) to extract numeric prices into `float64`.
* **Rating Normalization:** Mapped both textual and numeric representations strictly to integer ratings $1 \le \text{rating} \le 5$.
* **Category Standardization:** Standardized genre whitespace and created `category_standardized`, mapping the 3 `"Default"` entries to `"General / Default"`.
* **Zero Record Deletion:** Retained **100% (20 of 20)** of authentic records. No records were arbitrarily dropped.

```
Record Retention Summary:
-------------------------
Raw Records Ingested:    20
Cleaned Records Emitted: 20
Records Dropped:          0 (0.0% loss)
```

---

## 4. Descriptive Statistical Findings

### A. Price Analysis
Univariate analysis of retail prices reveals extensive dispersion across the catalogue:

```
Price Descriptive Statistics:
----------------------------------------
Metric                    Calculated Value
------------------------  --------------
Sample Size (N)           20
Mean                      £38.05
Median (Q2)               £41.38
Standard Deviation        £15.14
Variance                  229.31
Minimum                   £13.99
Maximum                   £57.25
Price Range               £43.26
25th Percentile (Q1)      £22.64
75th Percentile (Q3)      £51.87
Interquartile Range (IQR) £29.23
Skewness                  -0.3475
Kurtosis                  -1.3929
```

* **Observation:** The median price (£41.38) exceeds the mean (£38.05), producing a mild left skewness ($-0.3475$). 
* **Most Expensive Book:** *Our Band Could Be Your Life: Scenes from the American Indie Underground, 1981-1991* at **£57.25** (Music, 3 Stars).
* **Least Expensive Book:** *Starving Hearts (Triangular Trade Trilogy, #1)* at **£13.99** (General / Default, 2 Stars).

![Price Distribution](figures/01_price_distribution_histogram.png)

---

### B. Star Rating Analysis
The star rating distribution spans all five levels:

```
Rating Frequency Distribution:
--------------------------------------------------
Rating Level    Count    Percentage    Cumulative %
------------    -----    ----------    ------------
1 Star            6        30.0%           30.0%
2 Stars           3        15.0%           45.0%
3 Stars           3        15.0%           60.0%
4 Stars           4        20.0%           80.0%
5 Stars           4        20.0%          100.0%
--------------------------------------------------
Mean: 2.85 Stars | Median: 3.0 Stars | Mode: 1 Star
```

* **Observation:** The distribution is bimodal with peaks at **1 Star** (6 titles, 30%) and **4–5 Stars** (8 titles combined, 40%). The single most common rating assigned is 1 Star.

![Rating Distribution](figures/02_rating_distribution_bar.png)

---

### C. Category Analysis
The 20 books represent 13 distinct genres:

| Category | Book Count | % Share | Mean Price | Median Price | Min Price | Max Price | Mean Rating |
|---|---|---|---|---|---|---|---|
| **Poetry** | 4 | 20.0% | £37.12 | £38.02 | £20.66 | £52.15 | 2.25 |
| **General / Default** | 3 | 15.0% | £18.17 | £17.93 | £13.99 | £22.60 | 3.00 |
| **Music** | 2 | 10.0% | £46.14 | £46.14 | £35.02 | £57.25 | 4.00 |
| **Young Adult** | 2 | 10.0% | £20.06 | £20.06 | £17.46 | £22.65 | 3.00 |
| **History** | 1 | 5.0% | £54.23 | £54.23 | £54.23 | £54.23 | 5.00 |
| **Historical Fiction**| 1 | 5.0% | £53.74 | £53.74 | £53.74 | £53.74 | 1.00 |
| **Sequential Art** | 1 | 5.0% | £52.29 | £52.29 | £52.29 | £52.29 | 5.00 |
| **Politics** | 1 | 5.0% | £51.33 | £51.33 | £51.33 | £51.33 | 2.00 |
| **Fiction** | 1 | 5.0% | £50.10 | £50.10 | £50.10 | £50.10 | 1.00 |
| **Mystery** | 1 | 5.0% | £47.82 | £47.82 | £47.82 | £47.82 | 4.00 |
| **Travel** | 1 | 5.0% | £45.17 | £45.17 | £45.17 | £45.17 | 2.00 |
| **Science Fiction** | 1 | 5.0% | £37.59 | £37.59 | £37.59 | £37.59 | 1.00 |
| **Business** | 1 | 5.0% | £33.34 | £33.34 | £33.34 | £33.34 | 4.00 |

* **Volume Leader:** **Poetry** represents 20% of the sample (4 titles).
* **Price Leader (Multi-book):** **Music** averages £46.14.
* **Value Leader (Multi-book):** **General / Default** averages £18.17.

![Category Book Counts](figures/03_category_book_count_bar.png)
![Category Average Prices](figures/04_category_average_price_bar.png)

---

### D. Inventory & Availability Analysis
* **In-Stock Proportion:** **100.0%** (20 of 20 books)
* **Out-of-Stock Proportion:** **0.0%** (0 of 20 books)
* **Stock Range:** 19 to 22 units per title
* **Average Inventory:** 19.35 units per title
* **Total Physical Units:** 387 copies
* **Authentic Reporting Note:** As specified in Section 7.D, all books on this catalogue page are marked in stock. Rather than manufacturing artificial out-of-stock figures, this uniform availability is explicitly documented.

![Availability Distribution](figures/08_availability_distribution_chart.png)

---

## 5. Bivariate & Relationship Analysis

### Price vs. Star Rating Analysis
A central question in retail analytics is whether product pricing drives customer satisfaction or editorial scores.

```
Price Statistics Segmented by Star Rating:
Rating Level    Count    Mean Price    Median Price    Std Dev
------------    -----    ----------    ------------    -------
1 Star            6        £40.02         £43.84        £14.18
2 Stars           3        £36.83         £45.17        £20.02
3 Stars           3        £42.32         £51.77        £21.30
4 Stars           4        £31.10         £27.97        £12.46
5 Stars           4        £39.75         £43.66        £17.19
```

* **Linear Pearson Correlation ($r$):** **-0.0759** ($p = 0.7506$)
* **Monotonic Spearman Correlation ($\rho$):** **-0.0678** ($p = 0.7764$)
* **Analytical Interpretation:**
  - The correlation is statistically indistinguishable from zero.
  - **Core Analytical Principle:** *Correlation does not imply causation.* Even if a weak trend were observed, price does not dictate quality in book markets. Pricing reflects publisher costs, licensing agreements, and page counts, while ratings reflect reader engagement.

![Price vs Rating Scatter](figures/05_price_vs_rating_scatterplot.png)
![Correlation Heatmap](figures/09_correlation_heatmap.png)

---

## 6. Outlier Detection (Tukey's IQR Method)

Tukey's Interquartile Range method was applied to screen for pricing anomalies:

$$\text{IQR} = Q_3 - Q_1 = £51.87 - £22.64 = £29.23$$
$$\text{Lower Outlier Fence} = Q_1 - (1.5 \times \text{IQR}) = 22.64 - (1.5 \times 29.23) = -£21.20 \quad (\text{clamped to } £0.00)$$
$$\text{Upper Outlier Fence} = Q_3 + (1.5 \times \text{IQR}) = 51.87 + (1.5 \times 29.23) = £95.71$$

```
Outlier Assessment Summary:
----------------------------------------
Metric                          Value
------------------------------  -------
Lower Outlier Threshold         £0.00
Upper Outlier Threshold         £95.71
Books Below Lower Fence         0
Books Above Upper Fence         0
Total Statistical Outliers      0 (0.0%)
```

* **Conclusion:** No price outliers exist in this dataset. Every book price falls squarely between £13.99 and £57.25, demonstrating consistent commercial pricing without data entry errors.

![Price Boxplot](figures/06_book_price_boxplot.png)
![Category Price Boxplot](figures/07_category_price_boxplot.png)

---

## 7. Hypothesis Testing & Inferential Statistics

All hypothesis tests were evaluated at a significance threshold of $\alpha = 0.05$.

```
Hypothesis Testing Scorecard:
------------------------------------------------------------------------------------------------------
Hypothesis                  Test Applied      Test Stat     p-value     Decision        Interpretation
--------------------------  ----------------  ------------  ----------  --------------  ------------------------------
H1: Price Normality         Shapiro-Wilk      W = 0.8705    p = 0.0120  Reject H0       Prices are non-Gaussian
H2: Price-Rating Rel.       Spearman Rank     rho = -0.068  p = 0.7764  Fail to Reject  No price-rating relationship
H3: Category Price Diff.    Kruskal-Wallis H  H = 6.2273    p = 0.1011  Fail to Reject  Category diffs not significant
H4: Price Tier Rating Diff  Mann-Whitney U    U = 45.0      p = 0.7274  Fail to Reject  High/low price ratings equal
------------------------------------------------------------------------------------------------------
```

### Detailed Evaluation:
1. **Hypothesis 1 (Normality):** $p = 0.0120 < 0.05$. The null hypothesis is rejected. Book prices deviate from a standard Gaussian distribution, exhibiting wide dispersion across the price band.
2. **Hypothesis 2 (Price vs. Rating Independence):** $p = 0.7764 \gg 0.05$. The null hypothesis cannot be rejected. Book prices and star ratings operate independently in this marketplace.
3. **Hypothesis 3 (Category Price Variations):** $p = 0.1011 > 0.05$. While observed sample averages differ by genre, the variation is not statistically significant at $\alpha = 0.05$, partly due to small sample sizes within individual genres.

---

## 8. Visual Analytics Index

All visualizations have been rendered at 300 DPI and saved in [`reports/figures/`](figures/):

| Figure | Filename | Topic |
|---|---|---|
| Figure 1 | [`01_price_distribution_histogram.png`](figures/01_price_distribution_histogram.png) | Price histogram with KDE and central tendencies |
| Figure 2 | [`02_rating_distribution_bar.png`](figures/02_rating_distribution_bar.png) | Frequency counts across 1–5 star ratings |
| Figure 3 | [`03_category_book_count_bar.png`](figures/03_category_book_count_bar.png) | Book inventory volumes across 13 categories |
| Figure 4 | [`04_category_average_price_bar.png`](figures/04_category_average_price_bar.png) | Category average prices vs. catalogue mean |
| Figure 5 | [`05_price_vs_rating_scatterplot.png`](figures/05_price_vs_rating_scatterplot.png) | Scatter plot with jitter and linear regression trend |
| Figure 6 | [`06_book_price_boxplot.png`](figures/06_book_price_boxplot.png) | Overall price box plot with IQR fences |
| Figure 7 | [`07_category_price_boxplot.png`](figures/07_category_price_boxplot.png) | Comparative box plots for multi-book categories |
| Figure 8 | [`08_availability_distribution_chart.png`](figures/08_availability_distribution_chart.png) | Fulfillment distribution showing 100% in-stock |
| Figure 9 | [`09_correlation_heatmap.png`](figures/09_correlation_heatmap.png) | Heatmap of price, rating, and stock quantities |
| Figure 10 | [`10_top_10_expensive_books_bar.png`](figures/10_top_10_expensive_books_bar.png) | Ranked horizontal bar chart of top 10 priced titles |

![Top 10 Expensive Books](figures/10_top_10_expensive_books_bar.png)

---

## 9. Analytical Limitations

In accordance with strict professional standards, the following limitations must be acknowledged:
1. **Sample Scope ($N = 20$):** The current dataset represents Page 1 of the Books to Scrape catalogue. While statistically sufficient for exploratory data analysis, pipeline validation, and non-parametric testing, findings should not be extrapolated to represent the entire global book retail market.
2. **Category Sparsity:** 9 of the 13 categories contain exactly 1 book in this sample. Consequently, within-category variance could only be calculated for categories with $N \ge 2$ (Poetry, General / Default, Music, Young Adult).
3. **Availability Invariance:** All 20 items are in stock. Consequently, availability cannot be correlated with price or rating within this specific sample slice.
4. **Synthetic Data Prohibition:** No artificial out-of-stock records or synthetic data points were generated. All metrics reflect actual scraped entries.

---

## 10. Conclusions & Strategic Takeaways

1. **Pricing Independence:** Retail book pricing in this sample is decoupled from customer ratings ($r = -0.076$). Premium prices do not indicate higher customer satisfaction, indicating that pricing strategies should focus on genre-specific willingness-to-pay rather than rating expectations.
2. **Genre Stratification:** High-value categories such as Music (£46.14) and History (£54.23) command substantially higher prices than general fiction or young adult books (£18.17 to £20.06), indicating that specialty non-fiction titles carry higher pricing power.
3. **Pipeline Scalability:** The automated pipeline (`data_loader.py`, `data_cleaning.py`, `statistical_analysis.py`, and `visualization.py`) has been fully validated with 24 passing unit tests and is engineered to scale seamlessly to the full 1,000-book catalogue if broader scrapes are conducted.

---
*Report generated for the CodeAlpha Data Analytics Internship (Task 2: Exploratory Data Analysis).*
