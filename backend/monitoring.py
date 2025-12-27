"""
Monitoring and logging utilities for production
"""
import logging
import json
from datetime import datetime
from typing import Dict, Any
import os

# Setup structured logging
class JSONFormatter(logging.Formatter):
    """Format logs as JSON for better parsing"""
    def format(self, record):
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
        }
        
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        
        return json.dumps(log_data)


def setup_logging():
    """Configure logging for production"""
    log_level = os.getenv("LOG_LEVEL", "INFO")
    
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())
    
    logger = logging.getLogger()
    logger.setLevel(log_level)
    logger.addHandler(handler)
    
    return logger


# Prediction tracking
class PredictionTracker:
    """Track predictions for monitoring and analytics"""
    def __init__(self):
        self.predictions = []
        self.max_history = 1000
    
    def log_prediction(self, features: Dict[str, Any], prediction: float, 
                      response_time: float, client_ip: str):
        """Log a prediction for monitoring"""
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "prediction": prediction,
            "response_time_ms": response_time * 1000,
            "client_ip": client_ip,
            "features_summary": {
                "gr_liv_area": features.get("gr_liv_area"),
                "overall_qual": features.get("overall_qual"),
                "year_built": features.get("year_built"),
            }
        }
        
        self.predictions.append(entry)
        
        # Keep only recent predictions
        if len(self.predictions) > self.max_history:
            self.predictions = self.predictions[-self.max_history:]
    
    def get_stats(self) -> Dict[str, Any]:
        """Get prediction statistics"""
        if not self.predictions:
            return {"total_predictions": 0}
        
        predictions_values = [p["prediction"] for p in self.predictions]
        response_times = [p["response_time_ms"] for p in self.predictions]
        
        return {
            "total_predictions": len(self.predictions),
            "avg_prediction": sum(predictions_values) / len(predictions_values),
            "min_prediction": min(predictions_values),
            "max_prediction": max(predictions_values),
            "avg_response_time_ms": sum(response_times) / len(response_times),
            "last_prediction_time": self.predictions[-1]["timestamp"],
        }


# Global tracker instance
prediction_tracker = PredictionTracker()


# Health check utilities
def check_model_health(model) -> Dict[str, Any]:
    """Check if model is healthy and ready"""
    if model is None:
        return {
            "status": "unhealthy",
            "reason": "Model not loaded"
        }
    
    try:
        # Try a simple prediction to verify model works
        import pandas as pd
        import numpy as np
        
        test_data = pd.DataFrame([{
            "Order": 1, "PID": 1, "MS SubClass": 60,
            "Lot Frontage": 65.0, "Lot Area": 8450,
            "Overall Qual": 7, "Overall Cond": 5,
            "Year Built": 2003, "Year Remod/Add": 2003,
            "Mas Vnr Area": 196.0, "BsmtFin SF 1": 706,
            "BsmtFin SF 2": 0, "Bsmt Unf SF": 150,
            "Total Bsmt SF": 856, "1st Flr SF": 856,
            "2nd Flr SF": 854, "Low Qual Fin SF": 0,
            "Gr Liv Area": 1710, "Bsmt Full Bath": 1,
            "Bsmt Half Bath": 0, "Full Bath": 2,
            "Half Bath": 1, "Bedroom AbvGr": 3,
            "Kitchen AbvGr": 1, "TotRms AbvGrd": 8,
            "Fireplaces": 0, "Garage Yr Blt": 2003,
            "Garage Cars": 2, "Garage Area": 548,
            "Wood Deck SF": 0, "Open Porch SF": 61,
            "Enclosed Porch": 0, "3Ssn Porch": 0,
            "Screen Porch": 0, "Pool Area": 0,
            "Misc Val": 0, "Mo Sold": 2, "Yr Sold": 2008
        }])
        
        prediction = model.predict(test_data)
        
        if np.isnan(prediction[0]) or not np.isfinite(prediction[0]):
            return {
                "status": "unhealthy",
                "reason": "Model producing invalid predictions"
            }
        
        return {
            "status": "healthy",
            "test_prediction": float(prediction[0])
        }
        
    except Exception as e:
        return {
            "status": "unhealthy",
            "reason": f"Model test failed: {str(e)}"
        }
