import pandas as pd
from src.config import settings
from src.utils.logger import logger

def load_data(df: pd.DataFrame):
    """
    Saves the processed data to the designated path.
    """
    logger.info(f"Saving processed data to {settings.PROCESSED_DATA_PATH}")
    settings.PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(settings.PROCESSED_DATA_PATH, index=False)
    logger.info("Data loading complete.")
