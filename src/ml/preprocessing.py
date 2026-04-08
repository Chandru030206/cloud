import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from src.utils.logger import logger
import pickle
from src.config import settings

def preprocess_for_training(df: pd.DataFrame):
    """
    Splits data into train/test sets and scales features.
    """
    logger.info("Preprocessing data for training...")
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save scaler for inference
    settings.SCALER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(settings.SCALER_PATH, "wb") as f:
        pickle.dump(scaler, f)
    
    logger.info(f"Scaler saved to {settings.SCALER_PATH}")
    return X_train_scaled, X_test_scaled, y_train, y_test
