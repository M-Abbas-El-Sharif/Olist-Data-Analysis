"""
Data Cleaning Module for Olist E-Commerce Dataset

Functions to handle missing values, remove duplicates, and validate data quality.
"""

import pandas as pd
import numpy as np


def load_datasets(data_path: str) -> dict:
    """
    Load all Olist datasets from CSV files.

    Args:
        data_path: Path to the directory containing CSV files

    Returns:
        Dictionary with dataset names as keys and DataFrames as values
    """
    datasets = {
        'Orders': pd.read_csv(f'{data_path}/olist_orders_dataset.csv'),
        'Customers': pd.read_csv(f'{data_path}/olist_customers_dataset.csv'),
        'Order Items': pd.read_csv(f'{data_path}/olist_order_items_dataset.csv'),
        'Products': pd.read_csv(f'{data_path}/olist_products_dataset.csv'),
        'Payments': pd.read_csv(f'{data_path}/olist_order_payments_dataset.csv'),
        'Sellers': pd.read_csv(f'{data_path}/olist_sellers_dataset.csv'),
        'Order Reviews': pd.read_csv(f'{data_path}/olist_order_reviews_dataset.csv')
    }
    return datasets


def check_data_health(df_dict: dict) -> dict:
    """
    Generate comprehensive data health report for all datasets.

    Args:
        df_dict: Dictionary of DataFrames to analyze

    Returns:
        Dictionary with health metrics
    """
    health_report = {}

    for name, df in df_dict.items():
        duplicates = df.duplicated().sum()
        missing = df.isnull().sum()

        health_report[name] = {
            'rows': df.shape[0],
            'columns': df.shape[1],
            'duplicates': duplicates,
            'missing_values': missing[missing > 0].to_dict() if (missing > 0).any() else {}
        }

    return health_report


def clean_orders(df_orders: pd.DataFrame) -> pd.DataFrame:
    """
    Clean Orders dataset by removing rows with missing delivery dates.

    Args:
        df_orders: Orders DataFrame

    Returns:
        Cleaned Orders DataFrame (delivery-complete orders only)
    """
    original_count = len(df_orders)
    df_clean = df_orders.dropna(subset=['order_delivered_customer_date'])
    rows_removed = original_count - len(df_clean)

    print(f"Orders cleaning: {original_count:,} → {len(df_clean):,} rows (removed {rows_removed:,})")

    return df_clean


def clean_products(df_products: pd.DataFrame) -> pd.DataFrame:
    """
    Clean Products dataset by handling missing values.

    Args:
        df_products: Products DataFrame

    Returns:
        Cleaned Products DataFrame
    """
    df_clean = df_products.copy()

    # Fill categorical missing with 'Unknown'
    df_clean['product_category_name'] = df_clean['product_category_name'].fillna('Unknown')

    # Fill text lengths and photo counts with 0
    text_cols = ['product_name_lenght', 'product_description_lenght', 'product_photos_qty']
    df_clean[text_cols] = df_clean[text_cols].fillna(0)

    # Fill physical dimensions with median
    dimension_cols = ['product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']
    for col in dimension_cols:
        median_val = df_clean[col].median()
        df_clean[col] = df_clean[col].fillna(median_val)

    print(f"Products cleaned: Missing values imputed successfully")

    return df_clean


def clean_reviews(df_reviews: pd.DataFrame) -> pd.DataFrame:
    """
    Clean Reviews dataset by handling missing comment text.

    Args:
        df_reviews: Reviews DataFrame

    Returns:
        Cleaned Reviews DataFrame
    """
    df_clean = df_reviews.copy()

    df_clean['review_comment_title'] = df_clean['review_comment_title'].fillna('No Title')
    df_clean['review_comment_message'] = df_clean['review_comment_message'].fillna('No Message')

    print(f"Reviews cleaned: Missing comments filled")

    return df_clean


def detect_outliers_iqr(series: pd.Series, column_name: str = '') -> pd.DataFrame:
    """
    Detect outliers using Interquartile Range (IQR) method.

    Args:
        series: Series to analyze
        column_name: Name of the column (for reporting)

    Returns:
        DataFrame of outlier rows
    """
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = series[(series < lower_limit) | (series > upper_limit)]

    print(f"{column_name} outliers: {len(outliers):,} ({len(outliers)/len(series)*100:.2f}%)")

    return outliers
