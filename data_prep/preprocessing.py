"""
Preprocessing utilities for churn prediction pipeline.
"""

import pandas as pd
import numpy as np
from typing import List, Optional
import seaborn as sns
import matplotlib.pyplot as plt


def handle_missing_values(df: pd.DataFrame, strategy: str = 'median') -> pd.DataFrame:
    """
    Handle missing values in the dataset.
    
    Args:
        df: Input DataFrame
        strategy: Imputation strategy ('median', 'mean', 'mode', 'drop')
    
    Returns:
        DataFrame with missing values handled. Note that this is just a test
    """
    df_clean = df.copy()
    
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
    categorical_cols = df_clean.select_dtypes(include=['object']).columns
    
    if strategy == 'median':
        df_clean[numeric_cols] = df_clean[numeric_cols].fillna(
            df_clean[numeric_cols].median()
        )
    elif strategy == 'mean':
        df_clean[numeric_cols] = df_clean[numeric_cols].fillna(
            df_clean[numeric_cols].mean()
        )
    elif strategy == 'drop':
        df_clean = df_clean.dropna()
    
    # Always use mode for categorical
    for col in categorical_cols:
        df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])
    
    return df_clean


def encode_categoricals(
    df: pd.DataFrame, 
    columns: Optional[List[str]] = None
) -> pd.DataFrame:
    """
    One-hot encode categorical columns.
    
    Args:
        df: Input DataFrame
        columns: Specific columns to encode (default: all object columns)
    
    Returns:
        DataFrame with encoded categorical features
    """
    df_encoded = df.copy()
    
    if columns is None:
        columns = df_encoded.select_dtypes(include=['object']).columns.tolist()
    
    df_encoded = pd.get_dummies(df_encoded, columns=columns, drop_first=True)
    
    return df_encoded


def scale_features(df: pd.DataFrame, exclude_cols: List[str] = None) -> pd.DataFrame:
    """
    Standardize numeric features.
    """
    from sklearn.preprocessing import StandardScaler
    
    df_scaled = df.copy()
    exclude_cols = exclude_cols or []
    
    numeric_cols = [
        col for col in df_scaled.select_dtypes(include=[np.number]).columns
        if col not in exclude_cols
    ]
    
    scaler = StandardScaler()
    df_scaled[numeric_cols] = scaler.fit_transform(df_scaled[numeric_cols])
    
    return df_scaled
