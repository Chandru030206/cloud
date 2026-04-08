import sys
import pandas as pd
from pathlib import Path

# Add project root to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from src.config import settings
from src.utils.logger import logger
from src.ml.preprocessing import preprocess_for_training
from src.ml.training import train_best_model

def run_training():
    """
    Orchestrates the model training process.
    """
    logger.info("--- Starting Model Training ---")
    
    if not settings.PROCESSED_DATA_PATH.exists():
        logger.error(f"Processed data not found at {settings.PROCESSED_DATA_PATH}. Please run ETL first.")
        sys.exit(1)
        
    df = pd.read_csv(settings.PROCESSED_DATA_PATH)
    X_train, X_test, y_train, y_test = preprocess_for_training(df)
    train_best_model(X_train, X_test, y_train, y_test)
    
    logger.info("--- Training Successfully Completed ---")

if __name__ == "__main__":
    run_training()
