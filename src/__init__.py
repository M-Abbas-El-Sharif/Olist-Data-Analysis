"""
Olist E-Commerce Data Analysis - Source Code

Modules:
- data_cleaning: Functions for data validation and cleaning
- feature_engineering: Functions for feature creation and merging
"""

from .data_cleaning import load_datasets, check_data_health, clean_orders, clean_products, clean_reviews
from .feature_engineering import extract_temporal_features, calculate_item_totals, aggregate_reviews, merge_datasets

__all__ = [
    'load_datasets',
    'check_data_health',
    'clean_orders',
    'clean_products',
    'clean_reviews',
    'extract_temporal_features',
    'calculate_item_totals',
    'aggregate_reviews',
    'merge_datasets'
]
