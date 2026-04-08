from src.ml.inference import get_inference_engine
from src.utils.recommendation import get_recommendation
from src.utils.logger import logger

class PredictionService:
    def __init__(self):
        # The engine will be loaded when needed
        pass

    def get_prediction_result(self, input_data: dict):
        """
        Processes prediction request and adds health recommendations.
        """
        try:
            engine = get_inference_engine()
            prediction, probability = engine.predict(input_data)
            recommendation = get_recommendation(prediction, probability)
            
            return {
                "prediction": int(prediction),
                "probability": float(probability),
                "risk_level": "High" if prediction == 1 else "Low",
                "recommendation": recommendation
            }
        except Exception as e:
            logger.error(f"Prediction service error: {str(e)}")
            raise e

prediction_service = PredictionService()
