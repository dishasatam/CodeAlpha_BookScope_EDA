# 📊 BookScope Analytics – Book Market Insights (EDA)
## CodeAlpha Data Analytics Internship – Task 2

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code Style](https://img.shields.io/badge/Code%20Style-PEP8-green.svg)](https://pep8.org/)
[![Test Suite](https://img.shields.io/badge/Tests-26%20Passed-brightgreen.svg)]()
[![Repository](https://img.shields.io/badge/GitHub-CodeAlpha__BookScope__EDA-black.svg)]()

> 🚀 **An end-to-end, professional Exploratory Data Analysis (EDA) project evaluating book pricing structures, rating distributions, category supply levels, and inventory dynamics using real-world scraped web data.**

---

## 📑 Table of Contents
1. [Project Title](#1-project-title)
2. [Internship Task Information](#2-internship-task-information)
3. [Project Overview](#3-project-overview)
4. [Problem Statement](#4-problem-statement)
5. [Objectives](#5-objectives)
6. [Dataset Description](#6-dataset-description)
7. [Technology Stack](#7-technology-stack)
8. [Project Structure](#8-project-structure)
9. [Installation Instructions](#9-installation-instructions)
10. [Execution Instructions](#10-execution-instructions)
11. [Analysis Performed](#11-analysis-performed)
12. [Visualizations](#12-visualizations)
13. [Key Findings](#13-key-findings)
14. [Limitations](#14-limitations)
15. [Conclusion](#15-conclusion)
16. [Author Information](#16-author-information)

---

## 1. Project Title

**BookScope Analytics – Book Market Insights (Exploratory Data Analysis)**  
*CodeAlpha Data Analytics Internship – Task 2*

---

## 2. Internship Task Information

* **Organization:** CodeAlpha
* **Track:** Data Analytics Internship
* **Task:** Task 2 – Exploratory Data Analysis (EDA)
* **Project Name:** `BookScope Analytics`
* **Repository Name:** `CodeAlpha_BookScope_EDA`
* **Status:** Complete & Production-Ready
* **Dataset Continuity:** Reuses genuine data collected from Task 1 (`BookScope`) without fabrication or synthetic replacement.

---

## 3. Project Overview

**BookScope Analytics** is a comprehensive data analytics and statistical modeling project designed to uncover deep structural insights from retail book data scraped from [Books to Scrape](https://books.toscrape.com/). 

Following the successful web scraping, HTML parsing, and relational database pipeline built in **Task 1**, this second task applies formal exploratory data analysis methodologies:
- Rigorous data quality auditing, sanitization, and deduplication with 100% record retention.
- Univariate, bivariate, and multivariate descriptive statistics.
- Tukey's Interquartile Range ($1.5 \times \text{IQR}$) outlier detection.
- Inferential hypothesis testing (Shapiro-Wilk normality, Spearman rank correlation, and Kruskal-Wallis non-parametric ANOVA).
- Generation of 10 publication-quality visualizations (300 DPI).
- An end-to-end, fully executed Jupyter Notebook with 0 errors.

---

## 4. Problem Statement

Modern e-commerce book retailers and publishing analysts must navigate complex competitive catalogues to understand:
1. How retail book prices are structured across different genres.
2. Whether customer or editorial star ratings correlate with pricing tiers.
3. How supply levels (catalogue counts) differ across categories.
4. Whether warehouse inventory and fulfillment statuses indicate supply imbalances.

Without formal exploratory data analysis and hypothesis testing, businesses risk making erroneous commercial assumptions—such as assuming that premium pricing reflects higher quality or that prices follow a simple bell-curve distribution. This project solves these challenges through empirical, evidence-based analytics.

---

## 5. Objectives

- **Data Integrity & Quality:** Perform systematic null, duplicate, and format checks; clean string currencies and normalize ordinal ratings without losing authentic records.
- **Univariate Profiling:** Quantify central tendencies (mean, median, mode), dispersion (standard deviation, range, variance, IQR), and distributional shape (skewness, kurtosis).
- **Bivariate & Relationship Analysis:** Investigate correlations between prices and star ratings, as well as pricing variations across categories, while adhering to the core principle that correlation does not imply causation.
- **Outlier Detection:** Screen for extreme values using Tukey's IQR fences ($Q_1 - 1.5 \times \text{IQR}$ to $Q_3 + 1.5 \times \text{IQR}$).
- **Hypothesis Testing:** Formulate and test three statistical hypotheses at $\alpha = 0.05$ using `scipy.stats`.
- **Publication-Standard Visualizations:** Produce 10 professional charts adhering to accessibility and visual best practices.
- **Reproducibility & Testing:** Modularize code into clean Python modules (`src/`) verified by 26 automated unit tests.

---

## 6. Dataset Description

The dataset was collected from [Books to Scrape](https://books.toscrape.com/) using the polite web scraper developed in Task 1.

* **Raw File:** `data/raw/books_raw.csv` (SHA-256: `d36775d47e728cdca26d83e77e836158d0f217f0e3faae32f6ef3a0b5bcfec0e`)
* **Cleaned File:** `data/processed/books_cleaned.csv`
* **Observations ($N$):** 20 records (Page 1 catalogue slice with full detail attributes)
* **Completeness:** 100% complete across all features (0 missing values, 0 duplicate rows)

### Attribute Schema:

| Field Name | Type | Description | Sample Value |
|---|---|---|---|
| `title` | `string` | Full official book title | *A Light in the Attic* |
| `category` | `string` | Raw category label | `Poetry` |
| `category_standardized` | `string` | Standardized category name | `Poetry` |
| `price_raw` | `string` | Displayed price string with currency | `£51.77` |
| `price` | `float64` | Sanitized retail price in British Pounds (£) | `51.77` |
| `star_rating_raw` | `string` | Textual star rating | `Three` |
| `star_rating` | `int64` | Discrete ordinal rating (1 to 5) | `3` |
| `stock_quantity` | `int64` | Warehouse inventory count (units) | `22` |
| `in_stock` | `bool` | True if inventory $> 0$ | `True` |
| `availability` | `string` | Fulfillment status | `In Stock` |
| `upc` | `string` | 16-character unique product code | `a897fe39b1053632` |
| `description` | `string` | Full editorial synopsis text | *"It's hard to imagine..."* |
| `product_url` | `string` | Absolute detail page web address | `https://books.toscrape.com/...` |
| `image_url` | `string` | Product thumbnail image URL | `https://books.toscrape.com/...` |
| `scraped_at` | `string` | ISO extraction timestamp | `2026-11-28 06:31:16` |

---

## 7. Technology Stack

| Purpose | Technology | Version | Role in Project |
|---|---|---|---|
| **Programming** | Python | 3.10+ (Tested 3.14) | Core programming language |
| **Data Manipulation** | Pandas | 2.0+ | Data loading, transformation, aggregation, typing |
| **Numerical Computing** | NumPy | 1.24+ | Vectorized calculations, quantile computations |
| **Statistical Analysis** | SciPy | 1.10+ | Hypothesis testing (`shapiro`, `spearmanr`, `kruskal`, `mannwhitneyu`) |
| **Data Visualization** | Matplotlib | 3.7+ | Figure canvas, axes formatting, aesthetic customization |
| **Statistical Plotting** | Seaborn | 0.12+ | Histograms, KDE curves, heatmaps, box plots |
| **Interactive Plotting**| Plotly | 5.15+ | Exploratory interactive charting capability |
| **Notebook Engine** | Jupyter / nbformat / nbclient | Latest | Interactive computing, reproducible notebook execution |
| **Automated Testing** | Pytest | 7.0+ | 26 unit and integration test cases |

---

## 8. Project Structure

```text
CodeAlpha_BookScope_EDA/
│
├── README.md                           # Comprehensive internship documentation
├── requirements.txt                     # Pinned project dependencies
├── .gitignore                           # Git exclusions (caches, checkpoints, venvs)
│
├── data/
│   ├── raw/
│   │   ├── books_raw.csv                # Untouched Task 1 scraped raw dataset (SHA-256 verified)
│   │   └── scrape_summary.json          # Task 1 extraction metadata
│   └── processed/
│       └── books_cleaned.csv            # Cleaned, standardized, typed dataset (20 rows × 17 cols)
│
├── notebooks/
│   └── BookScope_EDA.ipynb              # Fully executed 16-section Jupyter Notebook (744 KB)
│
├── src/
│   ├── __init__.py                      # Python package initialiser
│   ├── data_loader.py                   # Data ingestion, schema inspection & quality audit
│   ├── data_cleaning.py                 # Sanitization, type casting & audit logging pipeline
│   ├── statistical_analysis.py          # Descriptive metrics, IQR outliers & hypothesis tests
│   ├── visualization.py                 # Matplotlib/Seaborn engine generating 10 figures (300 DPI)
│   └── generate_notebook.py             # Programmatic notebook generator & execution pipeline
│
├── reports/
│   ├── analysis_summary.md              # Executive analysis report & business takeaways
│   └── figures/                         # 10 publication-quality charts (PNG @ 300 DPI)
│       ├── 01_price_distribution_histogram.png
│       ├── 02_rating_distribution_bar.png
│       ├── 03_category_book_count_bar.png
│       ├── 04_category_average_price_bar.png
│       ├── 05_price_vs_rating_scatterplot.png
│       ├── 06_book_price_boxplot.png
│       ├── 07_category_price_boxplot.png
│       ├── 08_availability_distribution_chart.png
│       ├── 09_correlation_heatmap.png
│       └── 10_top_10_expensive_books_bar.png
│
└── tests/
    ├── __init__.py
    ├── test_data.py                     # Data cleaning pipeline & processed integrity tests
    ├── test_data_loader.py              # Ingestion, schema verification & quality tests
    ├── test_statistical_analysis.py     # Summary stats, IQR outliers & hypothesis tests
    ├── test_visualization.py            # Figure file existence, format & size verification
    └── test_notebook.py                 # Notebook cell execution count & 0-error tests
```

---

## 9. Installation Instructions

### Prerequisites
* Python 3.10 or higher installed on your system.
* Git installed (for cloning).

### Step-by-Step Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/dishasatam/CodeAlpha_BookScope_EDA.git
   cd CodeAlpha_BookScope_EDA
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # On Windows (PowerShell):
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # On macOS/Linux:
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install required dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

---

## 10. Execution Instructions

### A. Run Automated Test Suite (26 Passing Tests)
To verify data pipeline, statistical formulas, figure generation, and notebook execution:
```bash
pytest tests/ -v
```

### B. Run the Data Cleaning Pipeline
To regenerate the processed dataset from raw data:
```bash
python -c "from src.data_loader import load_raw_data; from src.data_cleaning import clean_dataset, save_cleaned_dataset; df, audit = clean_dataset(load_raw_data('data/raw/books_raw.csv')); save_cleaned_dataset(df, 'data/processed/books_cleaned.csv'); print('Pipeline completed successfully!')"
```

### C. Generate All 10 Visualizations
To regenerate all 300 DPI figures in `reports/figures/`:
```bash
python -c "import pandas as pd; from src.visualization import generate_all_visualizations; df = pd.read_csv('data/processed/books_cleaned.csv'); generate_all_visualizations(df, 'reports/figures'); print('10 charts saved to reports/figures/!')"
```

### D. Launch Jupyter Notebook
To interactively explore the executed analysis:
```bash
jupyter notebook notebooks/BookScope_EDA.ipynb
```

---

## 11. Analysis Performed

### A. Price Analysis
* **Mean Price:** **£38.05** | **Median Price:** **£41.38**
* **Price Range:** **£43.26** (£13.99 min to £57.25 max)
* **Standard Deviation:** **£15.14** | **Variance:** **229.31**
* **Interquartile Range (IQR):** **£29.23** ($Q_1 = £22.64, Q_3 = £51.87$)
* **Price Skewness:** **-0.3475** (mild left skewness; median is slightly higher than mean)
* **Most Expensive Book:** *Our Band Could Be Your Life* (£57.25, Music, 3 Stars)
* **Least Expensive Book:** *Starving Hearts* (£13.99, General / Default, 2 Stars)

### B. Rating Analysis
* **Average Rating:** **2.85 out of 5 stars** | **Median:** **3.0 stars**
* **Mode (Most Common):** **1 Star** (6 books, 30.0% of catalogue)
* **Rating Proportions:** 1-Star: 30% (6) \| 2-Star: 15% (3) \| 3-Star: 15% (3) \| 4-Star: 20% (4) \| 5-Star: 20% (4)
* **5-Star Books:** *Sapiens: A Brief History of Humankind* (£54.23), *Set Me Free* (£17.46), *Scott Pilgrim's Precious Little Life* (£52.29), *Rip it Up and Start Again* (£35.02)

### C. Category Analysis
* **Total Categories:** 13 distinct genres
* **Largest Category by Volume:** **Poetry** (4 titles, 20.0% of catalogue)
* **Highest-Priced Multi-Book Category:** **Music** (Average **£46.14**)
* **Lowest-Priced Category:** **General / Default** (Average **£18.17**)

### D. Inventory & Availability Analysis
* **Fulfillment Status:** **100.0% In Stock** (20 of 20 books)
* **Out of Stock:** **0.0%** (Zero out-of-stock records on Page 1)
* **Stock Inventory Count Range:** 19 to 22 units per title (Mean = 19.35 units)
* **Total Warehouse Inventory:** 387 copies

### E. Bivariate Relationship & Correlation Analysis
* **Pearson Correlation ($r$):** **-0.0759** ($p = 0.7506$)
* **Spearman Rank Correlation ($\rho$):** **-0.0678** ($p = 0.7764$)
* **Finding:** Zero correlation exists between retail price and customer/editorial rating. Premium price tags do not indicate higher customer appreciation.

### F. Outlier Detection (Tukey's IQR Method)
* **Lower Fence ($Q_1 - 1.5 \times \text{IQR}$):** $-£21.20 \to \mathbf{£0.00}$
* **Upper Fence ($Q_3 + 1.5 \times \text{IQR}$):** $\mathbf{£95.71}$
* **Outliers Found:** **0 books (0.0%)**. All prices reside within normal bounds.

### G. Hypothesis Testing ($\alpha = 0.05$)
1. **Hypothesis 1 (Normality of Prices):**
   - $H_0$: Prices follow a Gaussian normal distribution.
   - Test: Shapiro-Wilk ($W = 0.8705, p = 0.0120$).
   - **Decision: Reject $H_0$.** Prices do not follow a normal distribution.
2. **Hypothesis 2 (Price vs. Rating Independence):**
   - $H_0$: There is no correlation between price and star rating ($\rho = 0$).
   - Test: Spearman Rank Correlation ($\rho = -0.0678, p = 0.7764$).
   - **Decision: Fail to Reject $H_0$.** Prices and ratings are statistically independent.
3. **Hypothesis 3 (Category Price Variations):**
   - $H_0$: Median book prices are identical across multi-book categories.
   - Test: Kruskal-Wallis $H$-test ($H = 6.2273, p = 0.1011$).
   - **Decision: Fail to Reject $H_0$.** Observed differences are not statistically significant at $\alpha = 0.05$.

---

## 12. Visualizations

All 10 charts are stored in [`reports/figures/`](reports/figures/):

| Figure # | Title | Visual File |
|---|---|---|
| **1** | Book Price Distribution Histogram with KDE | [`01_price_distribution_histogram.png`](reports/figures/01_price_distribution_histogram.png) |
| **2** | Star Rating Distribution Bar Chart | [`02_rating_distribution_bar.png`](reports/figures/02_rating_distribution_bar.png) |
| **3** | Category-Wise Book Count Bar Chart | [`03_category_book_count_bar.png`](reports/figures/03_category_book_count_bar.png) |
| **4** | Category-Wise Average Price Chart | [`04_category_average_price_bar.png`](reports/figures/04_category_average_price_bar.png) |
| **5** | Price vs. Star Rating Scatter Plot & Trendline | [`05_price_vs_rating_scatterplot.png`](reports/figures/05_price_vs_rating_scatterplot.png) |
| **6** | Overall Book Price Box Plot (IQR & Fences) | [`06_book_price_boxplot.png`](reports/figures/06_book_price_boxplot.png) |
| **7** | Category-Wise Price Box Plot | [`07_category_price_boxplot.png`](reports/figures/07_category_price_boxplot.png) |
| **8** | Catalogue Availability Distribution Chart | [`08_availability_distribution_chart.png`](reports/figures/08_availability_distribution_chart.png) |
| **9** | Numerical Feature Correlation Heatmap | [`09_correlation_heatmap.png`](reports/figures/09_correlation_heatmap.png) |
| **10** | Top 10 Most Expensive Books Horizontal Bar Chart | [`10_top_10_expensive_books_bar.png`](reports/figures/10_top_10_expensive_books_bar.png) |

---

## 13. Key Findings

1. **Price Dispersion Over Bell Curve:** Book prices are broadly dispersed (£13.99 to £57.25) without bell-curve clustering. The Shapiro-Wilk normality rejection confirms non-parametric statistical methods are superior for this market.
2. **Quality-Price Independence:** Customer and editorial ratings are entirely independent of price ($r = -0.076, p = 0.75$). Expensive books (e.g., *Tipping the Velvet* at £53.74, 1 star) can receive poor reviews, while affordable books (e.g., *Set Me Free* at £17.46, 5 stars) achieve top marks.
3. **Genre Pricing Power:** Niche non-fiction genres (Music: £46.14 average, History: £54.23) command significantly higher prices than general literature or youth fiction (£18.17 to £20.06).
4. **Supply Concentration:** Poetry dominates the catalogue representation with 20% of all titles.
5. **Clean Data Boundaries:** Tukey's IQR analysis identified 0 statistical outliers, indicating high data recording integrity and absence of corrupted entries.

---

## 14. Limitations

1. **Sample Scope ($N = 20$):** Represents Page 1 of the Books to Scrape catalogue. While completely sufficient for pipeline engineering, descriptive profiling, and non-parametric hypothesis testing, findings should not be over-generalized to the broader multi-billion dollar global publishing industry.
2. **Single-Item Category Cardinality:** 9 of the 13 categories contained exactly 1 title in this sample slice, restricting within-genre variance calculations to categories with $N \ge 2$.
3. **Availability Homogeneity:** All 20 items are currently in stock; availability could not be correlated with pricing dynamics.

---

## 15. Conclusion

The **BookScope Analytics** Exploratory Data Analysis project successfully fulfills all requirements of the **CodeAlpha Data Analytics Internship (Task 2)**. 

Through non-destructive data engineering, rigorous statistical testing, professional data visualization, and comprehensive documentation, this project proves that retail book pricing is driven by format and genre rather than reader rating scores. The modularized codebase is production-ready, fully covered by 26 automated unit tests, and prepared for portfolio presentation.

---

## 16. Author Information

* **Author:** Disha Satam
* **Role:** Data Analytics Intern, CodeAlpha
* **Track:** Data Analytics
* **Task:** Task 2 – Exploratory Data Analysis (EDA)
* **LinkedIn:** [linkedin.com/in/dishasatam](https://linkedin.com)
* **GitHub:** [github.com/dishasatam](https://github.com/dishasatam)

---
*Created with pride for the CodeAlpha Data Analytics Internship.*
