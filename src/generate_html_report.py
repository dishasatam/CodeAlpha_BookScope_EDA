"""
Generates an ultra-modern, interactive, responsive HTML report
for GitHub Pages deployment (docs/index.html and index.html)
featuring live search, interactive tabbed visualizations, and metric cards.
"""

import os
import json
import base64
import pandas as pd


def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("utf-8")
    return f"data:image/png;base64,{b64}"


def generate_html_report(clean_csv_path: str, figures_dir: str, output_paths: list):
    df = pd.read_csv(clean_csv_path)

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
        images_b64[f] = get_base64_image(p) if os.path.exists(p) else ""

    # Prepare table JSON for live interactive client-side search
    table_data = df[[
        "title", "category_standardized", "price", "star_rating",
        "stock_quantity", "availability", "upc"
    ]].to_dict(orient="records")
    table_json = json.dumps(table_data)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BookScope Analytics – Exploratory Data Analysis | CodeAlpha Task 2</title>
    <!-- Fonts & Icons -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
    
    <style>
        :root {{
            --primary: #2563eb;
            --primary-hover: #1d4ed8;
            --primary-light: #eff6ff;
            --accent: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --dark: #0f172a;
            --dark-card: #1e293b;
            --light-bg: #f8fafc;
            --border-color: #e2e8f0;
            --text-main: #1e293b;
            --text-muted: #64748b;
            --radius-md: 12px;
            --radius-lg: 18px;
            --shadow-subtle: 0 4px 20px -2px rgba(15, 23, 42, 0.05);
            --shadow-card: 0 10px 25px -5px rgba(15, 23, 42, 0.08), 0 8px 10px -6px rgba(15, 23, 42, 0.04);
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--light-bg);
            color: var(--text-main);
            line-height: 1.6;
            scroll-behavior: smooth;
        }}

        /* Sticky Glassmorphism Navbar */
        .navbar-custom {{
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(226, 232, 240, 0.8);
            position: sticky;
            top: 0;
            z-index: 1030;
            transition: all 0.3s ease;
        }}
        .navbar-brand {{
            font-weight: 800;
            font-size: 1.25rem;
            color: var(--dark) !important;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}
        .nav-link {{
            font-weight: 600;
            color: var(--text-muted) !important;
            font-size: 0.9rem;
            padding: 0.5rem 0.9rem !important;
            border-radius: 8px;
            transition: all 0.2s;
        }}
        .nav-link:hover, .nav-link.active {{
            color: var(--primary) !important;
            background: var(--primary-light);
        }}

        /* Hero Header */
        .hero-section {{
            background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e293b 80%, #1e3a8a 100%);
            color: white;
            padding: 4.5rem 1rem 3.5rem;
            margin-bottom: 2.5rem;
            position: relative;
            overflow: hidden;
        }}
        .hero-section::before {{
            content: '';
            position: absolute;
            top: -50%;
            right: -20%;
            width: 600px;
            height: 600px;
            background: radial-gradient(circle, rgba(37,99,235,0.18) 0%, rgba(0,0,0,0) 70%);
            pointer-events: none;
        }}
        .hero-title {{
            font-weight: 800;
            font-size: 2.5rem;
            letter-spacing: -0.03em;
            line-height: 1.2;
        }}
        .badge-pill-hero {{
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #93c5fd;
            padding: 0.45rem 1rem;
            border-radius: 50rem;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            display: inline-block;
            margin-bottom: 1rem;
        }}

        /* Modern KPI Cards */
        .kpi-card {{
            background: white;
            border-radius: var(--radius-md);
            padding: 1.4rem 1.5rem;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow-subtle);
            transition: all 0.25s ease;
            position: relative;
            overflow: hidden;
        }}
        .kpi-card:hover {{
            transform: translateY(-4px);
            box-shadow: var(--shadow-card);
            border-color: #cbd5e1;
        }}
        .kpi-card::after {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: var(--primary);
        }}
        .kpi-card.accent-emerald::after {{ background: var(--accent); }}
        .kpi-card.accent-amber::after {{ background: var(--warning); }}
        .kpi-card.accent-purple::after {{ background: #8b5cf6; }}

        .kpi-label {{
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            margin-bottom: 0.35rem;
        }}
        .kpi-value {{
            font-size: 2.1rem;
            font-weight: 800;
            color: var(--dark);
            line-height: 1.1;
            margin-bottom: 0.35rem;
        }}
        .kpi-subtext {{
            font-size: 0.82rem;
            color: #64748b;
        }}

        /* Section Cards */
        .content-card {{
            background: white;
            border-radius: var(--radius-lg);
            padding: 2.25rem;
            margin-bottom: 2rem;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow-subtle);
        }}
        .section-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            border-bottom: 2px solid #f1f5f9;
            padding-bottom: 1rem;
            margin-bottom: 1.5rem;
            gap: 1rem;
        }}
        .section-heading {{
            font-weight: 800;
            font-size: 1.4rem;
            color: var(--dark);
            margin: 0;
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }}
        .section-heading i {{
            font-size: 1.25rem;
        }}

        /* Interactive Tabs */
        .nav-pills-custom {{
            background: #f1f5f9;
            padding: 0.35rem;
            border-radius: 12px;
            gap: 0.35rem;
            border: 1px solid #e2e8f0;
        }}
        .nav-pills-custom .nav-link {{
            border-radius: 8px;
            font-weight: 700;
            font-size: 0.85rem;
            color: #475569 !important;
            padding: 0.5rem 1rem !important;
            transition: all 0.2s;
        }}
        .nav-pills-custom .nav-link.active {{
            background: white;
            color: var(--primary) !important;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
        }}

        /* Chart Display */
        .chart-wrapper {{
            background: #ffffff;
            border-radius: var(--radius-md);
            border: 1px solid var(--border-color);
            padding: 1rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.03);
            text-align: center;
        }}
        .chart-img {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            transition: transform 0.2s ease;
        }}
        .chart-img:hover {{
            transform: scale(1.01);
        }}
        .chart-caption {{
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-top: 0.75rem;
            font-weight: 500;
        }}

        /* Hypothesis Cards */
        .hypo-card {{
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: var(--radius-md);
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.2rem;
            border-left: 5px solid var(--primary);
            transition: all 0.2s;
        }}
        .hypo-card:hover {{
            background: white;
            box-shadow: var(--shadow-subtle);
        }}
        .hypo-card.rejected {{
            border-left-color: var(--danger);
        }}
        .hypo-card.failed {{
            border-left-color: var(--accent);
        }}
        .hypo-title {{
            font-weight: 800;
            font-size: 1.05rem;
            color: var(--dark);
            margin-bottom: 0.5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .hypo-stat {{
            font-family: 'JetBrains Mono', monospace;
            background: #e2e8f0;
            padding: 0.2rem 0.5rem;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
        }}

        /* Interactive Data Table */
        .search-box {{
            position: relative;
            max-width: 320px;
        }}
        .search-box i {{
            position: absolute;
            left: 12px;
            top: 50%;
            transform: translateY(-50%);
            color: #94a3b8;
        }}
        .search-input {{
            padding-left: 36px;
            border-radius: 8px;
            border: 1px solid #cbd5e1;
            font-size: 0.9rem;
        }}
        .search-input:focus {{
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(37,99,235,0.15);
        }}
        .table-responsive {{
            border-radius: var(--radius-md);
            border: 1px solid var(--border-color);
            background: white;
        }}
        .custom-table {{
            margin-bottom: 0;
            font-size: 0.88rem;
        }}
        .custom-table thead th {{
            background: #0f172a;
            color: white;
            font-weight: 700;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding: 0.85rem 1rem;
            border: none;
        }}
        .custom-table tbody td {{
            padding: 0.75rem 1rem;
            vertical-align: middle;
            border-bottom: 1px solid #f1f5f9;
        }}
        .custom-table tbody tr:hover {{
            background-color: #f8fafc;
        }}

        /* Star Rating Display */
        .stars-gold {{
            color: #f59e0b;
            letter-spacing: 2px;
        }}

        /* Footer */
        footer {{
            background: var(--dark);
            color: #94a3b8;
            padding: 3rem 0;
            margin-top: 5rem;
            border-top: 1px solid #334155;
        }}
    </style>
</head>
<body>

    <!-- Sticky Navigation Bar -->
    <nav class="navbar navbar-expand-lg navbar-custom">
        <div class="container">
            <a class="navbar-brand" href="#">
                <span style="background: var(--primary); color: white; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; font-size: 1rem;">
                    <i class="fas fa-book-open"></i>
                </span>
                BookScope EDA
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navMenu">
                <ul class="navbar-nav ms-auto mb-2 mb-lg-0 align-items-center">
                    <li class="nav-item"><a class="nav-link" href="#overview">Overview</a></li>
                    <li class="nav-item"><a class="nav-link" href="#visualizations">Visual Analytics</a></li>
                    <li class="nav-item"><a class="nav-link" href="#hypotheses">Hypotheses</a></li>
                    <li class="nav-item"><a class="nav-link" href="#data-explorer">Data Explorer</a></li>
                    <li class="nav-item ms-lg-2">
                        <a class="btn btn-primary btn-sm px-3 fw-bold rounded-pill" href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA" target="_blank">
                            <i class="fab fa-github me-1"></i> GitHub Code
                        </a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>

    <!-- Hero Header -->
    <header class="hero-section text-center" id="overview">
        <div class="container position-relative">
            <span class="badge-pill-hero">
                <i class="fas fa-certificate me-1 text-warning"></i> CodeAlpha Internship &bull; Task 2
            </span>
            <h1 class="hero-title mb-3">BookScope Analytics – Book Market Insights</h1>
            <p class="lead text-light opacity-75 mx-auto mb-4" style="max-width: 780px;">
                An empirical Exploratory Data Analysis of book market pricing structures, customer rating dynamics, genre supply levels, and inventory distribution from <em>Books to Scrape</em>.
            </p>
            <div class="d-flex justify-content-center gap-3 flex-wrap">
                <a href="#visualizations" class="btn btn-light px-4 py-2 fw-bold rounded-pill">
                    <i class="fas fa-chart-pie me-1 text-primary"></i> Explore Visualizations
                </a>
                <a href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA/blob/main/notebooks/BookScope_EDA.ipynb" target="_blank" class="btn btn-outline-light px-4 py-2 fw-semibold rounded-pill">
                    <i class="fas fa-code me-1"></i> Executed Jupyter Notebook
                </a>
            </div>
        </div>
    </header>

    <main class="container">

        <!-- Executive Metrics Grid -->
        <div class="row g-3 mb-4">
            <div class="col-lg-3 col-6">
                <div class="kpi-card">
                    <div class="kpi-label">Average Price</div>
                    <div class="kpi-value">£38.05</div>
                    <div class="kpi-subtext">Median: £41.38 &bull; Std: £15.14</div>
                </div>
            </div>
            <div class="col-lg-3 col-6">
                <div class="kpi-card accent-emerald">
                    <div class="kpi-label">Price Range</div>
                    <div class="kpi-value">£43.26</div>
                    <div class="kpi-subtext">Min: £13.99 &bull; Max: £57.25</div>
                </div>
            </div>
            <div class="col-lg-3 col-6">
                <div class="kpi-card accent-amber">
                    <div class="kpi-label">Average Rating</div>
                    <div class="kpi-value">2.85 <span class="stars-gold" style="font-size: 1.3rem;">★</span></div>
                    <div class="kpi-subtext">Mode: 1 Star (6 books, 30%)</div>
                </div>
            </div>
            <div class="col-lg-3 col-6">
                <div class="kpi-card accent-purple">
                    <div class="kpi-label">Fulfillment Rate</div>
                    <div class="kpi-value">100%</div>
                    <div class="kpi-subtext">20/20 In Stock (0 Outliers)</div>
                </div>
            </div>
        </div>

        <!-- Visual Analytics Suite with Interactive Tabs -->
        <section class="content-card" id="visualizations">
            <div class="section-header">
                <div>
                    <h3 class="section-heading"><i class="fas fa-chart-line text-primary"></i> Exploratory Visual Analytics (10 Charts)</h3>
                    <p class="text-muted small mb-0">Navigate between analytical views using the tabs below.</p>
                </div>
                <!-- Nav Tabs -->
                <ul class="nav nav-pills nav-pills-custom" id="chartTabs" role="tablist">
                    <li class="nav-item">
                        <button class="nav-link active" data-bs-toggle="pill" data-bs-target="#tab-price" type="button">Price & Ratings</button>
                    </li>
                    <li class="nav-item">
                        <button class="nav-link" data-bs-toggle="pill" data-bs-target="#tab-categories" type="button">Category Supply</button>
                    </li>
                    <li class="nav-item">
                        <button class="nav-link" data-bs-toggle="pill" data-bs-target="#tab-correlations" type="button">Correlations & Boxplots</button>
                    </li>
                    <li class="nav-item">
                        <button class="nav-link" data-bs-toggle="pill" data-bs-target="#tab-extremes" type="button">Price Extremes</button>
                    </li>
                </ul>
            </div>

            <!-- Tab Panes -->
            <div class="tab-content">
                <!-- Tab 1: Price & Ratings -->
                <div class="tab-pane fade show active" id="tab-price">
                    <div class="row g-4">
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['01_price_distribution_histogram.png']}" alt="Price Distribution Histogram" class="chart-img">
                                <div class="chart-caption">Figure 1: Retail price distribution histogram with KDE curve and central tendency markers.</div>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['02_rating_distribution_bar.png']}" alt="Rating Distribution" class="chart-img">
                                <div class="chart-caption">Figure 2: Customer / editorial star rating distribution across 1 to 5 stars.</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Tab 2: Category Supply -->
                <div class="tab-pane fade" id="tab-categories">
                    <div class="row g-4">
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['03_category_book_count_bar.png']}" alt="Category Book Count" class="chart-img">
                                <div class="chart-caption">Figure 3: Supply volume by category (Poetry leads with 4 titles).</div>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['04_category_average_price_bar.png']}" alt="Category Average Price" class="chart-img">
                                <div class="chart-caption">Figure 4: Category average price vs. overall catalogue average (£38.05).</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Tab 3: Correlations & Outliers -->
                <div class="tab-pane fade" id="tab-correlations">
                    <div class="row g-4">
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['05_price_vs_rating_scatterplot.png']}" alt="Price vs Rating Scatter" class="chart-img">
                                <div class="chart-caption">Figure 5: Bivariate scatter plot with jitter and linear trendline (r = -0.076).</div>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['09_correlation_heatmap.png']}" alt="Correlation Matrix Heatmap" class="chart-img">
                                <div class="chart-caption">Figure 9: Diverging heatmap across numerical variables (Price, Rating, Stock).</div>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['06_book_price_boxplot.png']}" alt="Price Boxplot" class="chart-img">
                                <div class="chart-caption">Figure 6: Tukey's IQR boxplot showing zero outliers within fences.</div>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="chart-wrapper">
                                <img src="{images_b64['07_category_price_boxplot.png']}" alt="Category Price Boxplot" class="chart-img">
                                <div class="chart-caption">Figure 7: Comparative price boxplots for multi-title categories.</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Tab 4: Price Extremes & Availability -->
                <div class="tab-pane fade" id="tab-extremes">
                    <div class="row g-4">
                        <div class="col-lg-7">
                            <div class="chart-wrapper">
                                <img src="{images_b64['10_top_10_expensive_books_bar.png']}" alt="Top 10 Expensive Books" class="chart-img">
                                <div class="chart-caption">Figure 10: Top 10 most expensive titles ranked in catalogue.</div>
                            </div>
                        </div>
                        <div class="col-lg-5">
                            <div class="chart-wrapper">
                                <img src="{images_b64['08_availability_distribution_chart.png']}" alt="Availability Distribution" class="chart-img">
                                <div class="chart-caption">Figure 8: Inventory availability breakdown (100% In Stock).</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Hypothesis Testing Showcase -->
        <section class="content-card" id="hypotheses">
            <div class="section-header">
                <div>
                    <h3 class="section-heading"><i class="fas fa-flask text-danger"></i> Inferential Statistics & Hypothesis Testing</h3>
                    <p class="text-muted small mb-0">Formal testing conducted with SciPy at significance level &alpha; = 0.05.</p>
                </div>
            </div>

            <div class="hypo-card rejected">
                <div class="hypo-title">
                    <span>Hypothesis 1: Normality of Book Prices</span>
                    <span class="badge bg-danger rounded-pill px-3 py-2">Reject H0 (p &lt; 0.05)</span>
                </div>
                <p class="mb-2 text-muted small"><strong>H0:</strong> Book prices follow a normal Gaussian distribution. &bull; <strong>H1:</strong> Book prices do not follow a normal distribution.</p>
                <div class="d-flex align-items-center gap-3 flex-wrap">
                    <span class="hypo-stat">Test: Shapiro-Wilk</span>
                    <span class="hypo-stat">W = 0.8705</span>
                    <span class="hypo-stat">p-value = 0.0120</span>
                </div>
                <p class="mt-2 mb-0 small text-dark">
                    <strong>Interpretation:</strong> Since p = 0.0120 &lt; 0.05, we reject the null hypothesis. Book prices are widely spread across the spectrum (£13.99 to £57.25) rather than adhering to a bell curve.
                </p>
            </div>

            <div class="hypo-card failed">
                <div class="hypo-title">
                    <span>Hypothesis 2: Price vs. Star Rating Relationship</span>
                    <span class="badge bg-success rounded-pill px-3 py-2">Fail to Reject H0 (p &gt; 0.05)</span>
                </div>
                <p class="mb-2 text-muted small"><strong>H0:</strong> There is no correlation between price and star rating (&rho; = 0). &bull; <strong>H1:</strong> A significant correlation exists (&rho; &ne; 0).</p>
                <div class="d-flex align-items-center gap-3 flex-wrap">
                    <span class="hypo-stat">Test: Spearman Rank</span>
                    <span class="hypo-stat">&rho; = -0.0678</span>
                    <span class="hypo-stat">Pearson r = -0.0759</span>
                    <span class="hypo-stat">p-value = 0.7764</span>
                </div>
                <p class="mt-2 mb-0 small text-dark">
                    <strong>Interpretation:</strong> With p = 0.7764 &gt;&gt; 0.05, we fail to reject H0. Book pricing is completely independent of customer and editorial rating scores.
                </p>
            </div>

            <div class="hypo-card failed">
                <div class="hypo-title">
                    <span>Hypothesis 3: Price Differences Across Categories</span>
                    <span class="badge bg-success rounded-pill px-3 py-2">Fail to Reject H0 (p &gt; 0.05)</span>
                </div>
                <p class="mb-2 text-muted small"><strong>H0:</strong> Median book prices are equal across multi-book categories. &bull; <strong>H1:</strong> At least one category has a significantly different price.</p>
                <div class="d-flex align-items-center gap-3 flex-wrap">
                    <span class="hypo-stat">Test: Kruskal-Wallis</span>
                    <span class="hypo-stat">H = 6.2273</span>
                    <span class="hypo-stat">p-value = 0.1011</span>
                </div>
                <p class="mt-2 mb-0 small text-dark">
                    <strong>Interpretation:</strong> While observed category means differ (Music at £46.14 vs General at £18.17), the difference does not cross the threshold of statistical significance at &alpha; = 0.05.
                </p>
            </div>
        </section>

        <!-- Live Interactive Data Explorer -->
        <section class="content-card" id="data-explorer">
            <div class="section-header">
                <div>
                    <h3 class="section-heading"><i class="fas fa-table text-success"></i> Interactive Cleaned Data Explorer</h3>
                    <p class="text-muted small mb-0">Search and filter all 20 cleaned catalogue records in real time.</p>
                </div>
                <div class="d-flex gap-2">
                    <div class="search-box">
                        <i class="fas fa-search"></i>
                        <input type="text" id="searchInput" class="form-control search-input" placeholder="Search by title, genre...">
                    </div>
                </div>
            </div>

            <div class="table-responsive">
                <table class="table custom-table" id="booksTable">
                    <thead>
                        <tr>
                            <th>#</th>
                            <th>Book Title</th>
                            <th>Category</th>
                            <th>Retail Price</th>
                            <th>Star Rating</th>
                            <th>Stock Qty</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody id="tableBody">
                        <!-- Populated by JavaScript -->
                    </tbody>
                </table>
            </div>
            <div class="d-flex justify-content-between align-items-center mt-3 flex-wrap">
                <span class="small text-muted" id="rowCount">Showing 20 records</span>
                <button class="btn btn-outline-primary btn-sm rounded-pill fw-semibold" onclick="downloadCSV()">
                    <i class="fas fa-download me-1"></i> Download Cleaned CSV
                </button>
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="text-center">
        <div class="container">
            <p class="mb-1 text-light fw-bold">BookScope Analytics &bull; CodeAlpha Data Analytics Internship (Task 2)</p>
            <p class="small text-muted mb-2">Authored by <strong>Disha Satam</strong> &bull; Verified with 26 Automated Test Cases</p>
            <div class="d-flex justify-content-center gap-3 mt-3">
                <a href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA" target="_blank" class="text-light text-decoration-none small">
                    <i class="fab fa-github me-1"></i> GitHub Repository
                </a>
                <span class="text-secondary">&bull;</span>
                <a href="https://github.com/dishasatam" target="_blank" class="text-light text-decoration-none small">
                    <i class="fas fa-user me-1"></i> Profile
                </a>
            </div>
        </div>
    </footer>

    <!-- Bootstrap Bundle & Client-Side Interactive Script -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        const rawData = {table_json};

        function renderStars(rating) {{
            let s = '';
            for (let i = 0; i < rating; i++) s += '★';
            for (let i = rating; i < 5; i++) s += '☆';
            return `<span class="stars-gold">${{s}}</span> <small class="text-muted">(${{rating}}/5)</small>`;
        }}

        function renderTable(data) {{
            const tbody = document.getElementById('tableBody');
            tbody.innerHTML = '';
            data.forEach((row, idx) => {{
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td class="text-muted fw-bold">${{idx + 1}}</td>
                    <td class="fw-semibold text-dark">${{row.title}}</td>
                    <td><span class="badge bg-light text-dark border">${{row.category_standardized}}</span></td>
                    <td class="fw-bold text-primary">£${{parseFloat(row.price).toFixed(2)}}</td>
                    <td>${{renderStars(row.star_rating)}}</td>
                    <td><span class="badge bg-secondary-subtle text-secondary-emphasis">${{row.stock_quantity}} units</span></td>
                    <td><span class="badge bg-success-subtle text-success-emphasis"><i class="fas fa-check-circle me-1"></i>In Stock</span></td>
                `;
                tbody.appendChild(tr);
            }});
            document.getElementById('rowCount').innerText = `Showing ${{data.length}} of ${{rawData.length}} records`;
        }}

        // Live Search Filter
        document.getElementById('searchInput').addEventListener('input', function(e) {{
            const query = e.target.value.toLowerCase().trim();
            const filtered = rawData.filter(item => 
                item.title.toLowerCase().includes(query) ||
                item.category_standardized.toLowerCase().includes(query) ||
                item.price.toString().includes(query)
            );
            renderTable(filtered);
        }});

        // Download CSV from client data
        function downloadCSV() {{
            const headers = Object.keys(rawData[0]).join(',');
            const rows = rawData.map(r => Object.values(r).map(v => `"${{v}}"`).join(',')).join('\\n');
            const csvContent = "data:text/csv;charset=utf-8," + headers + "\\n" + rows;
            const encodedUri = encodeURI(csvContent);
            const link = document.createElement("a");
            link.setAttribute("href", encodedUri);
            link.setAttribute("download", "books_cleaned.csv");
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
        }}

        // Initial render
        renderTable(rawData);
    </script>
</body>
</html>
"""

    for out in output_paths:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Generated ultra-modern UI/UX report at: {out} ({len(html_content)} bytes)")


if __name__ == "__main__":
    clean_csv = os.path.join("..", "data", "processed", "books_cleaned.csv")
    fig_dir = os.path.join("..", "reports", "figures")
    out_docs = os.path.join("..", "docs", "index.html")
    out_root = os.path.join("..", "index.html")
    generate_html_report(clean_csv, fig_dir, [out_docs, out_root])
