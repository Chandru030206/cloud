from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from src.utils.logger import logger
import pickle
from src.config import settings

def train_best_model(X_train, X_test, y_train, y_test):
    """
    Trains multiple models and selects the one with the highest accuracy.
    """
    models = {
        "LogisticRegression": LogisticRegression(max_iter=1000),
        "RandomForest": RandomForestClassifier(n_estimators=100, random_state=42),
        "DecisionTree": DecisionTreeClassifier(random_state=42)
    }
    
    best_model = None
    best_accuracy = 0
    best_model_name = ""
    
    logger.info("Starting model training comparison...")
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        logger.info(f"{name} accuracy: {acc:.4f}")
        
        if acc > best_accuracy:
            best_accuracy = acc
            best_model = model
            best_model_name = name
            
    logger.info(f"Best model: {best_model_name} with accuracy: {best_accuracy:.4f}")
    
    # Save best model
    settings.MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(settings.MODEL_PATH, "wb") as f:
        pickle.dump(best_model, f)
        
    logger.info(f"Model saved to {settings.MODEL_PATH}")

    # OPTIONAL: Sync to Azure Cloud
    if settings.USE_AZURE:
        from src.utils.cloud_service import cloud_service
        logger.info("Synchronizing artifacts to Azure Blob Storage...")
        cloud_service.upload_file_to_azure(str(settings.MODEL_PATH), settings.MODEL_BLOB_NAME)
        cloud_service.upload_file_to_azure(str(settings.SCALER_PATH), settings.SCALER_BLOB_NAME)

    return best_model
