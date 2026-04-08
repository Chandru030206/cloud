import pandas as pd
from src.config import settings
from src.utils.logger import logger
from src.utils.cloud_service import cloud_service

def extract_data(from_azure: bool = None) -> pd.DataFrame:
    """
    Extracts data from either Azure Blob Storage or local path.
    'from_azure' parameter overrides settings.USE_AZURE if provided.
    """
    use_cloud = from_azure if from_azure is not None else settings.USE_AZURE

    if use_cloud:
        logger.info("Extracting data from Azure Cloud...")
        success = cloud_service.download_data(str(settings.RAW_DATA_PATH))
        if not success:
             logger.warning("Cloud extraction failed or skipped. Falling back to local data if available.")
    else:
        logger.info(f"Extracting data from local path: {settings.RAW_DATA_PATH}")
        if not settings.RAW_DATA_PATH.exists():
            logger.warning("Local raw data not found. Attempting to fetch sample...")
            cloud_service._fetch_local_data(str(settings.RAW_DATA_PATH))

    column_names = [
        'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
        'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
    ]
    
    # Read CSV. If the first row looks like data, it's likely missing headers.
    # The Pima dataset starts with numbers.
    df = pd.read_csv(settings.RAW_DATA_PATH, names=column_names, header=None if pd.read_csv(settings.RAW_DATA_PATH, nrows=0).columns[0].isdigit() else 0)
    
    # If the first row was actually headers, the above might be redundant but safe.
    # Let's simplify: if it matches expected count and first col is numeric, it's no-header.
    # Actually, the Pima dataset raw from GitHub has no headers.
    
    # Simple fix: Re-read with names if it looks like the raw file
    temp_df = pd.read_csv(settings.RAW_DATA_PATH, nrows=1)
    if temp_df.columns[0].replace('.','',1).isdigit():
        df = pd.read_csv(settings.RAW_DATA_PATH, names=column_names)
    else:
        df = pd.read_csv(settings.RAW_DATA_PATH)

    logger.info(f"Successfully extracted {len(df)} rows.")
    return df
