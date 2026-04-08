import os
import pandas as pd
import pytest
from src.ml.preprocessing import preprocess_for_training
from src.ml.training import train_best_model
from src.ml.inference import get_inference_engine
from src.config import settings

def test_ml_pipeline_and_prediction():
    # Setup dummy data
    data = {
        'Pregnancies': [1, 2, 3, 4, 5],
        'Glucose': [120, 130, 140, 150, 160],
        'BloodPressure': [70, 75, 80, 85, 90],
        'SkinThickness': [20, 25, 30, 35, 40],
        'Insulin': [80, 85, 90, 95, 100],
        'BMI': [25.0, 26.0, 27.0, 28.0, 29.0],
        'DiabetesPedigreeFunction': [0.5, 0.55, 0.6, 0.65, 0.7],
        'Age': [30, 31, 32, 33, 34],
        'Outcome': [0, 0, 1, 1, 0]
    }
    df = pd.DataFrame(data)
    
    # Preprocess
    X_train, X_test, y_train, y_test = preprocess_for_training(df)
    
    # Train
    model = train_best_model(X_train, X_test, y_train, y_test)
    assert model is not None
    
    # Check artifacts
    assert settings.MODEL_PATH.exists()
    assert settings.SCALER_PATH.exists()
    
    # Inference test
    engine = get_inference_engine()
    input_data = {
        'Pregnancies': 1, 'Glucose': 120, 'BloodPressure': 70, 
        'SkinThickness': 20, 'Insulin': 80, 'BMI': 25.0, 
        'DiabetesPedigreeFunction': 0.5, 'Age': 30
    }
    prediction, probability = engine.predict(input_data)
    
    assert prediction in [0, 1]
    assert 0 <= probability <= 1
