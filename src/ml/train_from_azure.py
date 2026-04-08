import sys
from pathlib import Path

# Add project root to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from src.etl.etl import run_etl
from src.ml.train import run_training
from src.utils.logger import logger

def run_full_pipeline_from_azure():
    """
    Executes the full pipeline: ETL (from Azure) then Training.
    """
    logger.info("--- Starting Full Azure Cloud to Model Pipeline ---")
    run_etl(from_azure=True)
    run_training()
    logger.info("--- Full Pipeline Completed ---")

if __name__ == "__main__":
    run_full_pipeline_from_azure()
