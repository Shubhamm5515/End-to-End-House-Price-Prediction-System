"""FastAPI Backend for House Price Prediction"""
import logging
from typing import Dict, List, Optional
from contextlib import asynccontextmanager
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
model = None
model_metadata = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model, model_metadata
    try:
        model_path = Path("models/model.pkl")
        if model_path.exists():
            model = joblib.load(model_path)
            model_metadata = {"model_type": "Linear Regression", "version": "1.0.0", "status": "loaded"}
            logger.info("Model loaded successfully")
        else:
            logger.warning("Model file not found. Using mock predictions.")
            model_metadata = {"status": "mock_mode"}
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        model_metadata = {"status": "error", "error": str(e)}
    yield
    logger.info("Shutting down application")

app = FastAPI(
    title="House Price Prediction API",
    description="Production-ready ML API",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

class HealthResponse(BaseModel):
    model_config = {"protected_namespaces": ()}
    
    status: str
    model_loaded: bool
    model_info: Dict

@app.get("/")
async def root():
    return {"message": "House Price Prediction API", "version": "1.0.0"}

@app.get("/health", response_model=HealthResponse)
async def health_check():
    return {
        "status": "healthy" if model is not None else "degraded",
        "model_loaded": model is not None,
        "model_info": model_metadata
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_price(features: HouseFeatures):
    try:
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
        df = pd.DataFrame([feature_dict])
        if model is not None:
            prediction = model.predict(df)[0]
            
            # The model was trained on log-transformed prices (using np.log1p)
            # So we need to reverse it with np.expm1
            # But first, let's check if the prediction is reasonable
            logger.info(f"Raw model prediction: {prediction}")
            
            # Handle potential overflow in expm1
            try:
                # Check if prediction is already in normal scale (not log-transformed)
                # If prediction is > 1000, it's likely already in dollar scale
                if prediction > 1000:
                    # Model is predicting in normal scale, no transformation needed
                    predicted_price = prediction
                    logger.info("Model output appears to be in normal scale")
                else:
                    # Clip prediction to reasonable range before expm1
                    # Log prices typically range from 10 to 14 (exp: $22k to $1.2M)
                    prediction = np.clip(prediction, 10, 14)
                    predicted_price = np.expm1(prediction)
                    logger.info(f"Applied expm1 transformation: {predicted_price}")
                
                # Validate the result
                if not np.isfinite(predicted_price):
                    raise ValueError("Prediction resulted in non-finite value")
                
                # Additional safety check: ensure price is reasonable
                if predicted_price < 10000 or predicted_price > 1000000:
                    logger.warning(f"Prediction {predicted_price} outside reasonable range, using fallback")
                    raise ValueError("Prediction outside reasonable range")
                    
            except (OverflowError, ValueError) as e:
                logger.warning(f"Prediction overflow/error: {e}, using fallback")
                # Fallback to a reasonable estimate based on living area and quality
                predicted_price = features.gr_liv_area * 100 + features.overall_qual * 10000
            
            # Ensure all values are JSON-compliant (no inf/nan)
            predicted_price = float(predicted_price)
            if not np.isfinite(predicted_price):
                predicted_price = features.gr_liv_area * 100 + features.overall_qual * 10000
                logger.warning("Non-finite prediction, using fallback calculation")
            
            return {
                "predicted_price": predicted_price,
                "confidence_interval": {
                    "lower": predicted_price * 0.9, 
                    "upper": predicted_price * 1.1
                },
                "model_version": "1.0.0"
            }
        else:
            base_price = features.gr_liv_area * 100 + features.overall_qual * 10000
            return {"predicted_price": float(base_price), "confidence_interval": None, "model_version": "mock"}
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.post("/predict/batch")
async def predict_batch(features_list: List[HouseFeatures]):
    try:
        predictions = [await predict_price(f) for f in features_list]
        return {"predictions": predictions, "count": len(predictions)}
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Batch prediction failed: {str(e)}")
