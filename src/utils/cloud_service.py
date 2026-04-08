import os
import pandas as pd
from azure.storage.blob import BlobServiceClient
from src.config import settings
from src.utils.logger import logger

class CloudService:
    def __init__(self):
        self.connection_string = settings.AZURE_STORAGE_CONNECTION_STRING
        self.container_name = settings.CONTAINER_NAME

    def download_file_from_azure(self, blob_name: str, destination_path: str) -> bool:
        """
        Downloads a specific file from Azure Blob Storage.
        """
        if not self.connection_string:
            logger.warning(f"No Azure Connection String. Skipping download of {blob_name}")
            return False

        try:
            logger.info(f"Downloading {blob_name} from Azure container '{self.container_name}'...")
            blob_service_client = BlobServiceClient.from_connection_string(self.connection_string)
            blob_client = blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )

            os.makedirs(os.path.dirname(destination_path), exist_ok=True)
            with open(destination_path, "wb") as download_file:
                download_file.write(blob_client.download_blob().readall())
            
            logger.info(f"Successfully saved {blob_name} to {destination_path}")
            return True
        except Exception as e:
            logger.error(f"Azure Download Error ({blob_name}): {str(e)}")
            return False

    def upload_file_to_azure(self, local_path: str, blob_name: str) -> bool:
        """
        Uploads a local file to Azure Blob Storage.
        """
        if not self.connection_string:
            logger.warning(f"No Azure Connection String. Skipping upload of {blob_name}")
            return False

        if not os.path.exists(local_path):
            logger.error(f"Local file not found for upload: {local_path}")
            return False

        try:
            logger.info(f"Uploading {local_path} to Azure as {blob_name}...")
            blob_service_client = BlobServiceClient.from_connection_string(self.connection_string)
            blob_client = blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )

            with open(local_path, "rb") as data:
                blob_client.upload_blob(data, overwrite=True)
            
            logger.info(f"Successfully uploaded {blob_name} to Azure.")
            return True
        except Exception as e:
            logger.error(f"Azure Upload Error ({blob_name}): {str(e)}")
            return False

    def download_data(self, destination_path: str) -> bool:
        """
        Legacy wrapper for downloading the main diabetes dataset.
        """
        if settings.USE_AZURE:
            success = self.download_file_from_azure(settings.BLOB_NAME, destination_path)
            if success:
                return True
        
        return self._fetch_local_data(destination_path)

    def _fetch_local_data(self, destination_path: str) -> bool:
        """
        Simulates data fetching by providing a sample of the Pima Indians Diabetes Dataset
        if the raw file doesn't exist.
        """
        if os.path.exists(destination_path):
            logger.info("Local data file already exists.")
            return True

        logger.info("Generating sample Pima Indians Diabetes data locally...")
        # URL for Pima Indians Diabetes Dataset
        url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
        column_names = [
            'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
        ]
        
        try:
            df = pd.read_csv(url, names=column_names)
            os.makedirs(os.path.dirname(destination_path), exist_ok=True)
            df.to_csv(destination_path, index=False)
            logger.info(f"Dataset downloaded and saved to {destination_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to fetch sample data: {e}")
            return False

cloud_service = CloudService()
