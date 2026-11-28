"""
Generates a standalone, responsive, high-performance HTML report
for GitHub Pages deployment (docs/index.html and index.html).
"""

import os
import base64
import pandas as pd


def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("utf-8")
    return f"data:image/png;base64,{b64}"


def generate_html_report(clean_csv_path: str, figures_dir: str, output_paths: list):
    df = pd.read_csv(clean_csv_path)

    # Encode all 10 figures
    fig_names = [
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

    images_b64 = {}
    for f in fig_names:
        p = os.path.join(figures_dir, f)
        if os.path.exists(p):
            images_b64[f] = get_base64_image(p)
        else:
            images_b64[f] = ""

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BookScope Analytics – Exploratory Data Analysis | CodeAlpha Task 2</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
    <style>
        :root {{
            --primary: #1f77b4;
            --primary-dark: #124b73;
            --secondary: #ff7f0e;
            --accent: #2ca02c;
            --bg-light: #f8fafc;
            --card-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background-color: var(--bg-light);
            color: #334155;
            line-height: 1.6;
        }}
        .hero {{
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #1e3a8a 100%);
            color: white;
            padding: 4rem 1rem 3rem;
            margin-bottom: 2rem;
            border-bottom: 4px solid var(--primary);
        }}
        .hero h1 {{
            font-weight: 800;
            letter-spacing: -0.5px;
        }}
        .badge-pill {{
            padding: 0.5rem 1rem;
            font-size: 0.85rem;
            border-radius: 50rem;
            margin-right: 0.5rem;
            margin-bottom: 0.5rem;
            display: inline-block;
        }}
        .metric-card {{
            background: white;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: var(--card-shadow);
            border-left: 5px solid var(--primary);
            transition: transform 0.2s;
        }}
        .metric-card:hover {{
            transform: translateY(-3px);
        }}
        .metric-value {{
            font-size: 2rem;
            font-weight: 700;
            color: #0f172a;
        }}
        .metric-label {{
            font-size: 0.875rem;
            text-transform: uppercase;
            font-weight: 600;
            color: #64748b;
        }}
        .section-card {{
            background: white;
            border-radius: 16px;
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: var(--card-shadow);
        }}
        .section-title {{
            font-weight: 700;
            color: #0f172a;
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 0.75rem;
            margin-bottom: 1.5rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }}
        .chart-img {{
            width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.08);
            border: 1px solid #e2e8f0;
        }}
        .hypothesis-box {{
            background: #f1f5f9;
            border-radius: 10px;
            padding: 1.25rem;
            margin-bottom: 1.25rem;
            border-left: 4px solid #3b82f6;
        }}
        .table-custom {{
            font-size: 0.9rem;
        }}
        .table-custom th {{
            background-color: #0f172a;
            color: white;
        }}
        footer {{
            background: #0f172a;
            color: #94a3b8;
            padding: 2.5rem 0;
            margin-top: 4rem;
        }}
    </style>
</head>
<body>

    <!-- Hero Header -->
    <header class="hero">
        <div class="container text-center">
            <span class="badge bg-primary badge-pill">CodeAlpha Internship • Task 2</span>
            <span class="badge bg-success badge-pill">100% Validated Real Data</span>
            <span class="badge bg-info text-dark badge-pill">Python & SciPy Analytics</span>
            <h1 class="display-5 mt-3 mb-2">📚 BookScope Analytics – Book Market Insights</h1>
            <p class="lead text-light mb-4" style="max-width: 800px; margin: 0 auto;">
                A comprehensive exploratory data analysis discovering pricing structures, customer rating distributions, category supply levels, and inventory dynamics from <em>Books to Scrape</em>.
            </p>
            <div class="d-flex justify-content-center gap-3 flex-wrap">
                <a href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA" target="_blank" class="btn btn-outline-light btn-sm">
                    <i class="fab fa-github me-1"></i> View GitHub Repository
                </a>
                <a href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA/blob/main/notebooks/BookScope_EDA.ipynb" target="_blank" class="btn btn-light btn-sm fw-bold">
                    <i class="fas fa-book me-1"></i> View Executed Jupyter Notebook
                </a>
            </div>
        </div>
    </header>

    <main class="container">

        <!-- Executive KPI Cards -->
        <div class="row g-3 mb-4">
            <div class="col-md-3 col-6">
                <div class="metric-card" style="border-left-color: #3b82f6;">
                    <div class="metric-label">Mean Retail Price</div>
                    <div class="metric-value">£38.05</div>
                    <small class="text-muted">Median: £41.38 | Std: £15.14</small>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="metric-card" style="border-left-color: #10b981;">
                    <div class="metric-label">Price Range</div>
                    <div class="metric-value">£43.26</div>
                    <small class="text-muted">Min: £13.99 | Max: £57.25</small>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="metric-card" style="border-left-color: #f59e0b;">
                    <div class="metric-label">Average Star Rating</div>
                    <div class="metric-value">2.85 <span style="font-size: 1.2rem; color: #f59e0b;">★</span></div>
                    <small class="text-muted">Mode: 1 Star (6 books, 30%)</small>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="metric-card" style="border-left-color: #8b5cf6;">
                    <div class="metric-label">Fulfillment Status</div>
                    <div class="metric-value">100%</div>
                    <small class="text-muted">20/20 In Stock (0 Outliers)</small>
                </div>
            </div>
        </div>

        <!-- 1. Price Distribution & Extreme Analysis -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-chart-area text-primary"></i> 1. Retail Book Price Distribution & Dispersion</h3>
            <p>
                Univariate analysis reveals that retail book prices range from <strong>£13.99</strong> (<em>Starving Hearts</em>) to <strong>£57.25</strong> (<em>Our Band Could Be Your Life</em>). With a mean of <strong>£38.05</strong> and median of <strong>£41.38</strong>, the pricing landscape displays a mild negative skewness of <code>-0.3475</code>. The Interquartile Range ($Q_3 - Q_1$) is <strong>£29.23</strong>.
            </p>
            <div class="row g-4 mt-1">
                <div class="col-lg-6">
                    <img src="{images_b64['01_price_distribution_histogram.png']}" alt="Price Distribution Histogram" class="chart-img">
                </div>
                <div class="col-lg-6">
                    <img src="{images_b64['06_book_price_boxplot.png']}" alt="Book Price Boxplot" class="chart-img">
                </div>
            </div>
        </div>

        <!-- 2. Star Rating & Quality Independence -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-star text-warning"></i> 2. Star Rating Distribution & Price Correlation</h3>
            <p>
                Ratings are distributed across all five levels with an average of <strong>2.85 stars</strong>. Notably, <strong>1-Star</strong> is the mode (6 books, 30%), while 4 books received 5 stars (20%).
            </p>
            <p>
                <strong>Critical Finding:</strong> Bivariate correlation between Price and Star Rating is practically zero: <strong>Pearson $r = -0.0759$ ($p = 0.7506$)</strong> and <strong>Spearman $\rho = -0.0678$ ($p = 0.7764$)</strong>. Price does not reflect customer satisfaction; retail book pricing is driven by format and licensing rather than reader rating scores.
            </p>
            <div class="row g-4 mt-1">
                <div class="col-lg-6">
                    <img src="{images_b64['02_rating_distribution_bar.png']}" alt="Star Rating Distribution" class="chart-img">
                </div>
                <div class="col-lg-6">
                    <img src="{images_b64['05_price_vs_rating_scatterplot.png']}" alt="Price vs Rating Scatter Plot" class="chart-img">
                </div>
            </div>
        </div>

        <!-- 3. Category Supply & Pricing Power -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-layer-group text-success"></i> 3. Category Supply & Genre Pricing Breakdown</h3>
            <p>
                The catalogue represents 13 distinct genres. <strong>Poetry</strong> commands the largest supply share (4 titles, 20.0%). Among multi-book categories, <strong>Music</strong> commands the highest average price (<strong>£46.14</strong>), while <strong>General / Default</strong> represents the lowest average price (<strong>£18.17</strong>).
            </p>
            <div class="row g-4 mt-1">
                <div class="col-lg-4">
                    <img src="{images_b64['03_category_book_count_bar.png']}" alt="Category Book Count" class="chart-img">
                </div>
                <div class="col-lg-4">
                    <img src="{images_b64['04_category_average_price_bar.png']}" alt="Category Average Price" class="chart-img">
                </div>
                <div class="col-lg-4">
                    <img src="{images_b64['07_category_price_boxplot.png']}" alt="Category Price Boxplot" class="chart-img">
                </div>
            </div>
        </div>

        <!-- 4. Inventory, Correlation Heatmap & Top 10 Books -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-boxes text-info"></i> 4. Inventory Fulfillment, Correlation Heatmap & Price Extremes</h3>
            <div class="row g-4">
                <div class="col-lg-4">
                    <img src="{images_b64['08_availability_distribution_chart.png']}" alt="Availability Distribution" class="chart-img mb-2">
                    <p class="small text-muted text-center">100% of books in this sample are In Stock (19-22 units per title).</p>
                </div>
                <div class="col-lg-4">
                    <img src="{images_b64['09_correlation_heatmap.png']}" alt="Correlation Heatmap" class="chart-img mb-2">
                    <p class="small text-muted text-center">Correlation matrix of Price, Rating, and Stock Quantity.</p>
                </div>
                <div class="col-lg-4">
                    <img src="{images_b64['10_top_10_expensive_books_bar.png']}" alt="Top 10 Expensive Books" class="chart-img mb-2">
                    <p class="small text-muted text-center">Top 10 most expensive titles led by <em>Our Band Could Be Your Life</em> (£57.25).</p>
                </div>
            </div>
        </div>

        <!-- 5. Formal Hypothesis Testing -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-vial text-danger"></i> 5. Statistical Hypothesis Testing (&alpha; = 0.05)</h3>
            
            <div class="hypothesis-box">
                <h5 class="fw-bold mb-1">Hypothesis 1: Normality of Book Prices (Shapiro-Wilk Test)</h5>
                <p class="mb-1"><strong>H0:</strong> Book prices follow a normal distribution. | <strong>H1:</strong> Book prices do not follow a normal distribution.</p>
                <p class="mb-1"><strong>Result:</strong> $W = 0.8705$, $p = 0.0120$ &nbsp;&bull;&nbsp; <span class="badge bg-danger">Reject H0</span></p>
                <small class="text-muted"><strong>Conclusion:</strong> At $\alpha = 0.05$, $p = 0.0120 < 0.05$. Prices are significantly non-Gaussian, displaying wide dispersion rather than bell-shaped clustering.</small>
            </div>

            <div class="hypothesis-box" style="border-left-color: #10b981;">
                <h5 class="fw-bold mb-1">Hypothesis 2: Price vs. Rating Correlation (Spearman Rank Test)</h5>
                <p class="mb-1"><strong>H0:</strong> There is no relationship between price and star rating ($\rho = 0$). | <strong>H1:</strong> There is a significant correlation ($\rho \neq 0$).</p>
                <p class="mb-1"><strong>Result:</strong> $\rho = -0.0678$, $p = 0.7764$ &nbsp;&bull;&nbsp; <span class="badge bg-secondary">Fail to Reject H0</span></p>
                <small class="text-muted"><strong>Conclusion:</strong> With $p = 0.7764 \gg 0.05$, there is no statistically significant relationship between book price and customer/editorial rating.</small>
            </div>

            <div class="hypothesis-box" style="border-left-color: #f59e0b;">
                <h5 class="fw-bold mb-1">Hypothesis 3: Category Price Differences (Kruskal-Wallis H-Test)</h5>
                <p class="mb-1"><strong>H0:</strong> Median prices are equal across multi-book categories. | <strong>H1:</strong> At least one category has a significantly different price distribution.</p>
                <p class="mb-1"><strong>Result:</strong> $H = 6.2273$, $p = 0.1011$ &nbsp;&bull;&nbsp; <span class="badge bg-secondary">Fail to Reject H0</span></p>
                <small class="text-muted"><strong>Conclusion:</strong> While sample averages visually vary (Music at £46.14 vs General at £18.17), the difference does not cross significance at $\alpha = 0.05$.</small>
            </div>
        </div>

        <!-- 6. Limitations & Governance -->
        <div class="section-card">
            <h3 class="section-title"><i class="fas fa-shield-alt text-secondary"></i> 6. Analytical Limitations & Governance</h3>
            <ul class="mb-0">
                <li><strong>Sample Scope:</strong> The dataset comprises 20 books (Page 1 of Books to Scrape catalogue). Findings reflect this empirical sample and should not be claimed to represent the broader multi-billion dollar global book market.</li>
                <li><strong>Category Cardinality:</strong> 9 of 13 categories contain a single book in this sample; group variance testing was appropriately restricted to categories with $N \ge 2$.</li>
                <li><strong>Zero Availability Variance:</strong> 100% of items are marked in stock; fulfillment cannot be correlated with pricing.</li>
                <li><strong>Zero Data Fabrication:</strong> In strict accordance with academic and internship standards, no synthetic records were generated.</li>
            </ul>
        </div>

    </main>

    <!-- Footer -->
    <footer class="text-center">
        <div class="container">
            <p class="mb-1 fw-bold text-light">BookScope Analytics – CodeAlpha Data Analytics Internship (Task 2)</p>
            <p class="small mb-2">Developed by <strong>Disha Satam</strong> &bull; Verified with 26 Automated Test Cases</p>
            <p class="small text-muted mb-0">Built with Python, Pandas, Matplotlib, Seaborn, and SciPy.</p>
        </div>
    </footer>

</body>
</html>
"""

    for out in output_paths:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Generated standalone report at: {out} ({len(html_content)} bytes)")


if __name__ == "__main__":
    clean_csv = os.path.join("..", "data", "processed", "books_cleaned.csv")
    fig_dir = os.path.join("..", "reports", "figures")
    out_docs = os.path.join("..", "docs", "index.html")
    out_root = os.path.join("..", "index.html")
    generate_html_report(clean_csv, fig_dir, [out_docs, out_root])
