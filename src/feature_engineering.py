"""
Feature Engineering Module for Olist E-Commerce Dataset

Functions to create derived features and engineer temporal/aggregate metrics.
"""

import pandas as pd
import numpy as np


def extract_temporal_features(df_orders: pd.DataFrame) -> pd.DataFrame:
    """
    Extract temporal features from order timestamps.

    Args:
        df_orders: Orders DataFrame

    Returns:
        Orders DataFrame with temporal features added
    """
    df = df_orders.copy()

    # Convert to datetime
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])

    # Extract features
    df['year'] = df['order_purchase_timestamp'].dt.year
    df['month'] = df['order_purchase_timestamp'].dt.month
    df['day_name'] = df['order_purchase_timestamp'].dt.day_name()
    df['hour'] = df['order_purchase_timestamp'].dt.hour

    print("✓ Temporal features extracted (year, month, day_name, hour)")

    return df


def calculate_item_totals(df_items: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total item price (price + freight).

    Args:
        df_items: Order Items DataFrame

    Returns:
        Order Items DataFrame with total_item_price column
    """
    df = df_items.copy()

    df['total_item_price'] = df['price'] + df['freight_value']

    print("✓ Total item price calculated (price + freight)")

    return df


def aggregate_reviews(df_reviews: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate review metrics by order.

    Args:
        df_reviews: Order Reviews DataFrame

    Returns:
        DataFrame with avg_rating and total_reviews per order
    """
    agg_reviews = df_reviews.groupby('order_id')['review_score'].agg([
        ('avg_rating', 'mean'),
        ('total_reviews', 'count')
    ]).reset_index()

    print("✓ Review metrics aggregated by order")

    return agg_reviews


def translate_categories(df_merged: pd.DataFrame, translation_path: str) -> pd.DataFrame:
    """
    Translate product categories from Portuguese to English.

    Args:
        df_merged: Merged DataFrame
        translation_path: Path to translation CSV file

    Returns:
        DataFrame with English category names
    """
    df = df_merged.copy()

    translation = pd.read_csv(translation_path)
    name_map = dict(zip(translation['product_category_name'],
                        translation['product_category_name_english']))

    df['category_english'] = df['product_category_name'].map(name_map).fillna(df['product_category_name'])

    print("✓ Product categories translated to English")

    return df


def merge_datasets(df_orders: pd.DataFrame,
                   df_items: pd.DataFrame,
                   df_reviews_agg: pd.DataFrame,
                   df_products: pd.DataFrame,
                   df_customers: pd.DataFrame) -> pd.DataFrame:
    """
    Merge all cleaned datasets into unified DataFrame.

    Args:
        df_orders: Cleaned orders with temporal features
        df_items: Order items with totals
        df_reviews_agg: Aggregated reviews
        df_products: Cleaned products
        df_customers: Customers data

    Returns:
        Unified merged DataFrame
    """
    # Merge orders with items
    df_merged = pd.merge(df_orders, df_items, on='order_id', how='left')

    # Merge with aggregated reviews
    df_merged = pd.merge(df_merged, df_reviews_agg, on='order_id', how='left')

    # Merge with products
    df_merged = pd.merge(df_merged, df_products, on='product_id', how='left')

    # Merge with customers
    df_merged = pd.merge(df_merged, df_customers, on='customer_id', how='left')

    print(f"✓ Datasets merged: {df_merged.shape[0]:,} rows × {df_merged.shape[1]} columns")

    return df_merged


def add_z_scores(df_merged: pd.DataFrame, columns: list = None) -> pd.DataFrame:
    """
    Add Z-scores for numerical columns to detect outliers.

    Args:
        df_merged: Merged DataFrame
        columns: List of columns to compute Z-scores for

    Returns:
        DataFrame with added Z-score columns
    """
    from scipy import stats

    df = df_merged.copy()

    if columns is None:
        columns = ['price']

    for col in columns:
        df[f'{col}_zscore'] = stats.zscore(df[col].dropna())

    print(f"✓ Z-scores calculated for {len(columns)} columns")

    return df


def create_period_column(df_merged: pd.DataFrame) -> pd.DataFrame:
    """
    Create Year-Month period for time series analysis.

    Args:
        df_merged: Merged DataFrame

    Returns:
        DataFrame with year_month column
    """
    df = df_merged.copy()

    df['year_month'] = df['order_purchase_timestamp'].dt.to_period('M').astype(str)

    print("✓ Year-Month period column created")

    return df
