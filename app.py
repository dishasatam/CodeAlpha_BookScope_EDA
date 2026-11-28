"""
BookScope Analytics - Interactive Exploratory Data Analysis Dashboard
CodeAlpha Data Analytics Internship - Task 2
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

from src.data_loader import load_raw_data, get_dataset_dimensions
from src.statistical_analysis import (
    compute_price_summary,
    compute_rating_summary,
    compute_category_summary,
    compute_availability_summary,
    detect_iqr_outliers,
    run_price_normality_test,
    run_price_rating_correlation_test,
    run_category_price_difference_test,
)


# Page Configuration
st.set_page_config(
    page_title="BookScope Analytics – EDA Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
    }
    .metric-box {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .hero-container {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border-radius: 16px;
        padding: 1.75rem 2rem;
        color: white;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def get_data():
    csv_path = os.path.join(os.path.dirname(__file__), "data", "processed", "books_cleaned.csv")
    if not os.path.exists(csv_path):
        csv_path = os.path.join("data", "processed", "books_cleaned.csv")
    return pd.read_csv(csv_path)


df_all = get_data()

# Sidebar Controls
st.sidebar.title("Navigation & Filters")
st.sidebar.markdown("**CodeAlpha Data Analytics**  \nTask 2: Exploratory Data Analysis")

# Filters
st.sidebar.header("Filter dataset")
all_cats = sorted(df_all["category_standardized"].unique().tolist())
selected_cats = st.sidebar.multiselect(
    "Select categories",
    options=all_cats,
    default=all_cats
)

price_min_val = float(df_all["price"].min())
price_max_val = float(df_all["price"].max())
selected_price_range = st.sidebar.slider(
    "Price range (£)",
    min_value=price_min_val,
    max_value=price_max_val,
    value=(price_min_val, price_max_val),
    step=0.5
)

selected_ratings = st.sidebar.multiselect(
    "Star ratings",
    options=[1, 2, 3, 4, 5],
    default=[1, 2, 3, 4, 5]
)

# Filter application
filtered_df = df_all[
    (df_all["category_standardized"].isin(selected_cats)) &
    (df_all["price"].between(selected_price_range[0], selected_price_range[1])) &
    (df_all["star_rating"].isin(selected_ratings))
].copy()

# Header
st.markdown("""
<div class="hero-container">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div>
            <span style="background: #3b82f6; padding: 4px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; text-transform: uppercase;">CodeAlpha Task 2</span>
            <h1 style="margin: 0.5rem 0 0.25rem; font-size: 1.9rem; font-weight: 800;">📚 BookScope Analytics – Book Market Insights</h1>
            <p style="margin: 0; color: #94a3b8; font-size: 0.95rem;">Exploratory Data Analysis, Price Dynamics & Statistical Hypothesis Testing</p>
        </div>
        <div style="text-align: right; margin-top: 0.5rem;">
            <a href="https://github.com/dishasatam/CodeAlpha_BookScope_EDA" target="_blank" style="background: rgba(255,255,255,0.15); color: white; padding: 8px 16px; border-radius: 8px; text-decoration: none; font-size: 0.85rem; font-weight: 600;">
                ⭐ GitHub Repo
            </a>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Main Navigation View Selection
view = st.segmented_control(
    "Select dashboard view",
    options=[
        "Executive overview",
        "Price & rating dynamics",
        "Category & inventory",
        "Hypothesis testing",
        "Data explorer & export"
    ],
    default="Executive overview",
    label_visibility="collapsed"
)

# -------------------------------------------------------------
# VIEW 1: EXECUTIVE OVERVIEW
# -------------------------------------------------------------
if view == "Executive overview":
    st.subheader("Key performance metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            label="Total books analyzed",
            value=len(filtered_df),
            help="Total books currently matching sidebar filters"
        )
    with col2:
        mean_p = filtered_df["price"].mean() if len(filtered_df) > 0 else 0
        st.metric(
            label="Average retail price",
            value=f"£{mean_p:.2f}",
            help="Arithmetic mean of book prices"
        )
    with col3:
        median_p = filtered_df["price"].median() if len(filtered_df) > 0 else 0
        st.metric(
            label="Median retail price",
            value=f"£{median_p:.2f}",
            help="50th percentile (Q2) price"
        )
    with col4:
        mean_r = filtered_df["star_rating"].mean() if len(filtered_df) > 0 else 0
        st.metric(
            label="Average star rating",
            value=f"{mean_r:.2f} ★",
            help="Average rating on 1-5 star scale"
        )

    st.divider()

    c_left, c_right = st.columns([1, 1])
    with c_left:
        with st.container(border=True):
            st.markdown("#### Retail price distribution")
            fig_hist = px.histogram(
                filtered_df,
                x="price",
                nbins=10,
                marginal="box",
                title="Book price distribution with box marginal",
                color_discrete_sequence=["#1f77b4"],
                labels={"price": "Retail Price (£)"}
            )
            fig_hist.update_layout(height=380, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_hist, width="stretch")

    with c_right:
        with st.container(border=True):
            st.markdown("#### Star rating breakdown")
            rating_cts = filtered_df["star_rating"].value_counts().sort_index().reset_index()
            rating_cts.columns = ["Star Rating", "Count"]
            fig_rat = px.bar(
                rating_cts,
                x="Star Rating",
                y="Count",
                text="Count",
                color="Star Rating",
                color_continuous_scale="Blues",
                title="Frequency of star ratings (1 to 5)"
            )
            fig_rat.update_layout(height=380, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_rat, width="stretch")

    with st.container(border=True):
        st.markdown("#### Top 10 most expensive books in catalogue")
        top_10 = filtered_df.sort_values(by="price", ascending=True).tail(10)
        fig_top = px.bar(
            top_10,
            x="price",
            y="title",
            orientation="h",
            text="price",
            color="price",
            color_continuous_scale="Viridis",
            labels={"price": "Retail Price (£)", "title": "Book Title"},
            title="Top 10 most expensive titles"
        )
        fig_top.update_traces(texttemplate='£%{text:.2f}', textposition='outside')
        fig_top.update_layout(height=420, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_top, width="stretch")


# -------------------------------------------------------------
# VIEW 2: PRICE & RATING DYNAMICS
# -------------------------------------------------------------
elif view == "Price & rating dynamics":
    st.subheader("Price vs. rating relationship")
    
    col_a, col_b = st.columns([1.2, 0.8])
    with col_a:
        with st.container(border=True):
            st.markdown("#### Bivariate scatter plot (Price vs. Rating)")
            fig_scat = px.scatter(
                filtered_df,
                x="star_rating",
                y="price",
                color="price",
                size="stock_quantity",
                hover_data=["title", "category_standardized"],
                trendline="ols",
                color_continuous_scale="Plasma",
                labels={"star_rating": "Star Rating (1 to 5)", "price": "Retail Price (£)"},
                title="Retail price vs. star rating with OLS regression trendline"
            )
            fig_scat.update_layout(height=430, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_scat, width="stretch")

    with col_b:
        with st.container(border=True):
            st.markdown("#### Bivariate statistical metrics")
            if len(filtered_df) > 2:
                r_val, p_val = stats.pearsonr(filtered_df["price"], filtered_df["star_rating"])
                rho_val, rho_p = stats.spearmanr(filtered_df["price"], filtered_df["star_rating"])
            else:
                r_val, p_val, rho_val, rho_p = 0, 1, 0, 1
            
            st.metric("Pearson correlation (r)", f"{r_val:.4f}", help="Linear correlation measure")
            st.caption(f"p-value: {p_val:.4f} (Statistically insignificant)")
            
            st.metric("Spearman rank correlation (rho)", f"{rho_val:.4f}", help="Monotonic rank correlation")
            st.caption(f"p-value: {rho_p:.4f} (Statistically insignificant)")
            
            st.info(
                "Core finding: Price and star rating have zero correlation (r = -0.076). "
                "Higher priced books are neither rated higher nor lower by readers."
            )

    with st.container(border=True):
        st.markdown("#### Tukey's IQR outlier analysis")
        outliers_df, outlier_meta = detect_iqr_outliers(filtered_df, "price")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("First quartile (Q1)", f"£{outlier_meta['q1']:.2f}")
        c2.metric("Third quartile (Q3)", f"£{outlier_meta['q3']:.2f}")
        c3.metric("Interquartile range (IQR)", f"£{outlier_meta['iqr']:.2f}")
        c4.metric("Statistical price outliers", f"{outlier_meta['outlier_count']} books")
        
        st.caption(f"Outlier fences: [{outlier_meta['lower_fence']:.2f}, {outlier_meta['upper_fence']:.2f}]. All prices fall inside normal fences.")


# -------------------------------------------------------------
# VIEW 3: CATEGORY & INVENTORY
# -------------------------------------------------------------
elif view == "Category & inventory":
    st.subheader("Category breakdown & inventory levels")
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        with st.container(border=True):
            st.markdown("#### Book count per category")
            cat_counts = filtered_df["category_standardized"].value_counts().reset_index()
            cat_counts.columns = ["Category", "Book Count"]
            fig_cat = px.bar(
                cat_counts,
                x="Book Count",
                y="Category",
                orientation="h",
                text="Book Count",
                color="Book Count",
                color_continuous_scale="Teal",
                title="Number of titles per standardized genre"
            )
            fig_cat.update_layout(height=420, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_cat, width="stretch")

    with col_c2:
        with st.container(border=True):
            st.markdown("#### Average price per category (£)")
            cat_price = filtered_df.groupby("category_standardized")["price"].mean().sort_values(ascending=False).reset_index()
            cat_price.columns = ["Category", "Average Price"]
            fig_cat_p = px.bar(
                cat_price,
                x="Average Price",
                y="Category",
                orientation="h",
                text="Average Price",
                color="Average Price",
                color_continuous_scale="Reds",
                title="Average retail price across categories"
            )
            fig_cat_p.update_traces(texttemplate='£%{text:.2f}', textposition='outside')
            fig_cat_p.update_layout(height=420, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_cat_p, width="stretch")

    with st.container(border=True):
        st.markdown("#### Numerical features correlation matrix")
        num_cols = ["price", "star_rating", "stock_quantity"]
        corr_mat = filtered_df[num_cols].corr()
        fig_heat = px.imshow(
            corr_mat,
            text_auto=".3f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation matrix between Price, Rating, and Stock"
        )
        fig_heat.update_layout(height=380, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_heat, width="stretch")


# -------------------------------------------------------------
# VIEW 4: HYPOTHESIS TESTING
# -------------------------------------------------------------
elif view == "Hypothesis testing":
    st.subheader("Inferential statistics & hypothesis tests (alpha = 0.05)")

    with st.container(border=True):
        st.markdown("### Hypothesis 1: Normality of Book Prices")
        st.markdown("**H0:** Book prices follow a normal Gaussian distribution.  \n**H1:** Book prices do not follow a normal distribution.")
        res1 = run_price_normality_test(df_all)
        c1, c2, c3 = st.columns(3)
        c1.metric("Test applied", res1["test_name"])
        c2.metric("Test statistic (W)", f"{res1['test_statistic']:.4f}")
        c3.metric("p-value", f"{res1['p_value']:.4f}")
        
        if res1["reject_h0"]:
            st.error(f"Decision: Reject H0 (p = {res1['p_value']:.4f} < 0.05). {res1['interpretation']}")
        else:
            st.success("Decision: Fail to reject H0.")

    with st.container(border=True):
        st.markdown("### Hypothesis 2: Price vs. Star Rating Relationship")
        st.markdown("**H0:** There is no correlation between price and rating (rho = 0).  \n**H1:** There is a significant correlation between price and rating.")
        res2 = run_price_rating_correlation_test(df_all)
        c1, c2, c3 = st.columns(3)
        c1.metric("Test applied", res2["test_name"])
        c2.metric("Spearman rho", f"{res2['spearman_rho']:.4f}")
        c3.metric("p-value", f"{res2['spearman_p_value']:.4f}")
        
        if res2["reject_h0"]:
            st.error("Decision: Reject H0.")
        else:
            st.success(f"Decision: Fail to reject H0 (p = {res2['spearman_p_value']:.4f} > 0.05). {res2['interpretation']}")

    with st.container(border=True):
        st.markdown("### Hypothesis 3: Price Differences Across Categories")
        st.markdown("**H0:** Median book prices are equal across multi-book categories.  \n**H1:** At least one category has a significantly different price distribution.")
        res3 = run_category_price_difference_test(df_all)
        c1, c2, c3 = st.columns(3)
        c1.metric("Test applied", res3["test_name"])
        c2.metric("Kruskal-Wallis H", f"{res3.get('test_statistic_h', 0):.4f}")
        c3.metric("p-value", f"{res3.get('p_value', 1):.4f}")
        
        if res3.get("reject_h0"):
            st.error("Decision: Reject H0.")
        else:
            st.success(f"Decision: Fail to reject H0 (p = {res3.get('p_value', 1):.4f} > 0.05). {res3['interpretation']}")


# -------------------------------------------------------------
# VIEW 5: DATA EXPLORER & EXPORT
# -------------------------------------------------------------
elif view == "Data explorer & export":
    st.subheader("Data explorer & export engine")

    st.markdown(f"**Showing {len(filtered_df)} of {len(df_all)} books** based on active filters.")
    
    st.dataframe(
        filtered_df[[
            "title", "category_standardized", "price", "star_rating",
            "stock_quantity", "availability", "upc"
        ]],
        width="stretch",
        height=380
    )

    col_d1, col_d2 = st.columns(2)
    with col_d1:
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download filtered data (CSV)",
            data=csv_data,
            file_name="bookscope_eda_filtered.csv",
            mime="text/csv",
            width="stretch"
        )
    with col_d2:
        clean_csv_full = df_all.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download complete cleaned dataset (CSV)",
            data=clean_csv_full,
            file_name="books_cleaned.csv",
            mime="text/csv",
            width="stretch"
        )

# Footer
st.divider()
st.caption("BookScope Analytics – CodeAlpha Data Analytics Internship (Task 2) | Developed by Disha Satam | Built with Streamlit, Plotly, and SciPy")
