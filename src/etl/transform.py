import pandas as pd
import numpy as np
from src.utils.logger import logger

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and transforms the raw diabetes data.
    - Handles zero values that should be NaN (Glucose, BloodPressure, etc.)
    - Imputes missing values with median
    """
    logger.info("Starting data transformation...")
    
    # List of columns where 0 is not a valid value
    cols_to_fix = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    
    # Replace 0 with NaN for these columns
    df[cols_to_fix] = df[cols_to_fix].replace(0, np.nan)
    
    # Impute NaN with median
    for col in cols_to_fix:
        df[col] = df[col].fillna(df[col].median())
        
    logger.info("Data transformation completed. Missing values handled.")
    return df
