"""
Production-Ready FastAPI Backend for House Price Prediction
Includes: Security, Monitoring, Rate Limiting, Logging
"""
import logging
import time
from typing import Dict, List, Optional
from contextlib import asynccontextmanager
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException, status, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import joblib
from pathlib import Path

# Import our security and monitoring modules
from monitoring import setup_logging, prediction_tracker, check_model_health
from security import verify_api_key, check_rate_limit, validate_house_features

# Setup logging
logger = setup_logging()

# Global variables
model = None
model_metadata = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    global model, model_metadata
    
    logger.info("Starting application...")
    
    try:
        model_path = Path("models/model.pkl")
        if model_path.exists():
            model = joblib.load(model_path)
            model_metadata = {
                "model_type": "Linear Regression Pipeline",
                "version": "1.0.0",
                "status": "loaded",
                "loaded_at": time.time()
            }
            logger.info("Model loaded successfully")
            
            # Perform health check
            health = check_model_health(model)
            logger.info(f"Model health check: {health}")
            
        else:
            logger.warning("Model file not found. Using mock mode.")
            model_metadata = {"status": "mock_mode"}
    except Exception as e:
        logger.error(f"Error loading model: {e}", exc_info=True)
        model_metadata = {"status": "error", "error": str(e)}
    
    yield
    
    logger.info("Shutting down application...")

# Initialize FastAPI app
app = FastAPI(
    title="House Price Prediction API",
    description="Production-ready ML API with security and monitoring",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost",
    "http://127.0.0.1:3000",
    # Add your production domain here
    # "https://yourdomain.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class HouseFeatures(BaseModel):
    order: int = Field(..., ge=1)
    pid: int
    ms_subclass: int = Field(..., ge=20, le=190)
    lot_frontage: float = Field(..., ge=0)
    lot_area: int = Field(..., ge=0)
    overall_qual: int = Field(..., ge=1, le=10)
    overall_cond: int = Field(..., ge=1, le=10)
    year_built: int = Field(..., ge=1800, le=2025)
    year_remod_add: int = Field(..., ge=1800, le=2025)
    mas_vnr_area: float = Field(..., ge=0)
    bsmtfin_sf_1: float = Field(..., ge=0)
    bsmtfin_sf_2: float = Field(..., ge=0)
    bsmt_unf_sf: float = Field(..., ge=0)
    total_bsmt_sf: float = Field(..., ge=0)
    first_flr_sf: int = Field(..., ge=0)
    second_flr_sf: int = Field(..., ge=0)
    low_qual_fin_sf: int = Field(..., ge=0)
    gr_liv_area: float = Field(..., ge=0)
    bsmt_full_bath: int = Field(..., ge=0)
    bsmt_half_bath: int = Field(..., ge=0)
    full_bath: int = Field(..., ge=0)
    half_bath: int = Field(..., ge=0)
    bedroom_abvgr: int = Field(..., ge=0)
    kitchen_abvgr: int = Field(..., ge=0)
    totrms_abvgrd: int = Field(..., ge=0)
    fireplaces: int = Field(..., ge=0)
    garage_yr_blt: int = Field(..., ge=0)
    garage_cars: int = Field(..., ge=0)
    garage_area: float = Field(..., ge=0)
    wood_deck_sf: float = Field(..., ge=0)
    open_porch_sf: int = Field(..., ge=0)
    enclosed_porch: int = Field(..., ge=0)
    three_ssn_porch: int = Field(..., ge=0)
    screen_porch: int = Field(..., ge=0)
    pool_area: int = Field(..., ge=0)
    misc_val: int = Field(..., ge=0)
    mo_sold: int = Field(..., ge=1, le=12)
    yr_sold: int = Field(..., ge=2000, le=2025)

class PredictionResponse(BaseModel):
    model_config = {"protected_namespaces": ()}
    
    predicted_price: float
    confidence_interval: Optional[Dict[str, float]] = None
    model_version: str
    response_time_ms: float

class HealthResponse(BaseModel):
    model_config = {"protected_namespaces": ()}
    
    status: str
    model_loaded: bool
    model_info: Dict
    uptime_seconds: float
    total_predictions: int

# Routes
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "House Price Prediction API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint for monitoring"""
    uptime = time.time() - model_metadata.get("loaded_at", time.time())
    stats = prediction_tracker.get_stats()
    
    return {
        "status": "healthy" if model is not None else "degraded",
        "model_loaded": model is not None,
        "model_info": model_metadata,
        "uptime_seconds": uptime,
        "total_predictions": stats.get("total_predictions", 0)
    }

@app.get("/stats")
async def get_stats(api_key: str = Depends(verify_api_key)):
    """Get prediction statistics (protected endpoint)"""
    return prediction_tracker.get_stats()

@app.post("/predict", response_model=PredictionResponse)
async def predict_price(
    request: Request,
    features: HouseFeatures,
    _: bool = Depends(check_rate_limit)
):
    """
    Predict house price based on features
    Rate limited to 10 requests per minute per IP
    """
    start_time = time.time()
    client_ip = request.client.host
    
    try:
        # Convert features to dict
        feature_dict = {
            "Order": features.order, "PID": features.pid, "MS SubClass": features.ms_subclass,
            "Lot Frontage": features.lot_frontage, "Lot Area": features.lot_area,
            "Overall Qual": features.overall_qual, "Overall Cond": features.overall_cond,
            "Year Built": features.year_built, "Year Remod/Add": features.year_remod_add,
            "Mas Vnr Area": features.mas_vnr_area, "BsmtFin SF 1": features.bsmtfin_sf_1,
            "BsmtFin SF 2": features.bsmtfin_sf_2, "Bsmt Unf SF": features.bsmt_unf_sf,
            "Total Bsmt SF": features.total_bsmt_sf, "1st Flr SF": features.first_flr_sf,
            "2nd Flr SF": features.second_flr_sf, "Low Qual Fin SF": features.low_qual_fin_sf,
            "Gr Liv Area": features.gr_liv_area, "Bsmt Full Bath": features.bsmt_full_bath,
            "Bsmt Half Bath": features.bsmt_half_bath, "Full Bath": features.full_bath,
            "Half Bath": features.half_bath, "Bedroom AbvGr": features.bedroom_abvgr,
            "Kitchen AbvGr": features.kitchen_abvgr, "TotRms AbvGrd": features.totrms_abvgrd,
            "Fireplaces": features.fireplaces, "Garage Yr Blt": features.garage_yr_blt,
            "Garage Cars": features.garage_cars, "Garage Area": features.garage_area,
            "Wood Deck SF": features.wood_deck_sf, "Open Porch SF": features.open_porch_sf,
            "Enclosed Porch": features.enclosed_porch, "3Ssn Porch": features.three_ssn_porch,
            "Screen Porch": features.screen_porch, "Pool Area": features.pool_area,
            "Misc Val": features.misc_val, "Mo Sold": features.mo_sold, "Yr Sold": features.yr_sold
        }
        
        # Validate features
        validate_house_features(feature_dict)
        
        df = pd.DataFrame([feature_dict])
        
        if model is not None:
            prediction = model.predict(df)[0]
            
            # Handle potential overflow
            try:
                prediction = np.clip(prediction, 10, 14)
                predicted_price = np.expm1(prediction)
                
                if not np.isfinite(predicted_price):
                    raise ValueError("Prediction resulted in non-finite value")
                    
            except (OverflowError, ValueError) as e:
                logger.warning(f"Prediction overflow: {e}, using fallback")
                predicted_price = features.gr_liv_area * 100 + features.overall_qual * 10000
            
            response_time = time.time() - start_time
            
            # Log prediction for monitoring
            prediction_tracker.log_prediction(
                feature_dict, predicted_price, response_time, client_ip
            )
            
            logger.info(f"Prediction: ${predicted_price:.2f}, Time: {response_time*1000:.2f}ms, IP: {client_ip}")
            
            return {
                "predicted_price": float(predicted_price),
                "confidence_interval": {
                    "lower": float(predicted_price * 0.9),
                    "upper": float(predicted_price * 1.1)
                },
                "model_version": "1.0.0",
                "response_time_ms": response_time * 1000
            }
        else:
            # Mock prediction
            base_price = features.gr_liv_area * 100 + features.overall_qual * 10000
            response_time = time.time() - start_time
            
            return {
                "predicted_price": float(base_price),
                "confidence_interval": None,
                "model_version": "mock",
                "response_time_ms": response_time * 1000
            }
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

@app.post("/predict/batch")
async def predict_batch(
    request: Request,
    features_list: List[HouseFeatures],
    api_key: str = Depends(verify_api_key)
):
    """
    Batch prediction endpoint (requires API key)
    """
    try:
        predictions = []
        for features in features_list:
            # Reuse single prediction logic
            pred = await predict_price(request, features, True)
            predictions.append(pred)
        
        return {
            "predictions": predictions,
            "count": len(predictions)
        }
    except Exception as e:
        logger.error(f"Batch prediction error: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Batch prediction failed: {str(e)}"
        )

# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom HTTP exception handler"""
    logger.warning(f"HTTP {exc.status_code}: {exc.detail} - {request.url}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "status_code": exc.status_code}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """General exception handler"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "status_code": 500}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
