import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Azure Configuration
AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
CONTAINER_NAME = os.getenv("CONTAINER_NAME", "diabetes-data")
BLOB_NAME = os.getenv("BLOB_NAME", "diabetes.csv")
MODEL_BLOB_NAME = os.getenv("MODEL_BLOB_NAME", "artifacts/model.pkl")
SCALER_BLOB_NAME = os.getenv("SCALER_BLOB_NAME", "artifacts/scaler.pkl")

# Toggle Azure Usage (Autodetect if connection string is provided)
USE_AZURE = os.getenv("USE_AZURE", "false").lower() == "true" or bool(AZURE_STORAGE_CONNECTION_STRING)

# Local Data Paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "diabetes.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_data.csv"
MODEL_PATH = BASE_DIR / "artifacts" / "model.pkl"
SCALER_PATH = BASE_DIR / "artifacts" / "scaler.pkl"

# API Configuration
PORT = int(os.getenv("PORT", 8000))
APP_ENV = os.getenv("APP_ENV", "development")
DEBUG = APP_ENV == "development"
