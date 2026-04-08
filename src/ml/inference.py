import pickle
import numpy as np
import pandas as pd
from src.config import settings
from src.utils.logger import logger

class InferenceEngine:
    def __init__(self):
        self.model = self._load_artifact(settings.MODEL_PATH)
        self.scaler = self._load_artifact(settings.SCALER_PATH)

    def _load_artifact(self, path):
        if not path.exists():
            logger.error(f"Artifact not found at {path}. Please run training first.")
            return None
        with open(path, "rb") as f:
            return pickle.load(f)

    def predict(self, input_data: dict):
        """
        Takes input dictionary, scales it, and returns prediction + probability.
        """
        if self.model is None or self.scaler is None:
            # Re-try loading (useful if they were just created)
            self.model = self._load_artifact(settings.MODEL_PATH)
            self.scaler = self._load_artifact(settings.SCALER_PATH)
            if self.model is None or self.scaler is None:
                raise Exception("Model or Scaler artifacts missing.")

        # Convert dict to DataFrame to maintain column order
        cols = [
            'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'
        ]
        df_input = pd.DataFrame([input_data])[cols]
        
        scaled_input = self.scaler.transform(df_input)
        prediction = int(self.model.predict(scaled_input)[0])
        probability = float(self.model.predict_proba(scaled_input)[0][1])
        
        return prediction, probability

# Singleton instance
# To allow re-loading easily, we'll initialize on demand or manually
inference_engine = None

def get_inference_engine():
    global inference_engine
    if inference_engine is None:
        # Patch for pickle.load (using pickle.load instead of pickle.get_load which doesn't exist)
        # I made a typo in the previous block, let's fix it here.
        inference_engine = InferenceEngine()
    return inference_engine
