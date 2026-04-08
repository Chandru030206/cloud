import sys
from pathlib import Path

# Add project root to sys.path for direct script execution
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from src.etl.extract import extract_data
from src.etl.transform import transform_data
from src.etl.load import load_data
from src.utils.logger import logger

def run_etl(from_azure: bool = False):
    """
    Orchestrates the full ETL pipeline.
    """
    try:
        logger.info("--- Starting ETL Pipeline ---")
        raw_df = extract_data(from_azure=from_azure)
        processed_df = transform_data(raw_df)
        load_data(processed_df)
        logger.info("--- ETL Pipeline Successfully Completed ---")
    except Exception as e:
        logger.error(f"ETL Pipeline failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run Diabetes ETL Pipeline")
    parser.add_argument("--azure", action="store_true", help="Fetch data from Azure Blob Storage")
    args = parser.parse_args()
    
    run_etl(from_azure=args.azure)
