import pandas as pd
import numpy as np
from src.etl.transform import transform_data

def test_transformation_logic():
    # Create sample raw data with zeros in columns that should have values
    data = {
        'Pregnancies': [1, 2],
        'Glucose': [120, 0],
        'BloodPressure': [70, 0],
        'SkinThickness': [0, 20],
        'Insulin': [80, 0],
        'BMI': [25.0, 0],
        'DiabetesPedigreeFunction': [0.5, 0.6],
        'Age': [30, 40],
        'Outcome': [0, 1]
    }
    df = pd.DataFrame(data)
    
    transformed_df = transform_data(df)
    
    # Check that zeros were replaced (imputed with median)
    assert not (transformed_df[['Glucose', 'BloodPressure', 'BMI']] == 0).any().any()
    assert transformed_df.isnull().sum().sum() == 0
    assert len(transformed_df) == 2
