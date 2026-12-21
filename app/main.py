
import logging

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

from app.config import settings
from app.core.model_manager import model_manager
from app.core.metrics import metrics
from app.core.cache import prediction_cache
from app.schemas.request import (
    PredictionRequest,
    PredictionResponse
)
from app.services.inference import run_prediction


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(message)s"
    ),
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# Application lifecycle
@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting application")

    # Load model once during startup
    model_manager.load_model()

    yield

    # Cleanup
    model_manager.unload_model()

    logger.info("Application stopped")


app = FastAPI(
    title=settings.APP_NAME,
    description="Concurrent AI Model Inference API",
    version="1.0.0",
    lifespan=lifespan
)


# Home endpoint
@app.get("/")
async def home():

    return {
        "message": "AI Inference Engine Running",
        "status": "healthy"
    }


# Prediction endpoint
@app.post(
    "/predict",
    response_model=PredictionResponse
)
async def predict(request: PredictionRequest):

    try:

        result = await run_prediction(
            request.text
        )

        return result

    except Exception as error:

        logger.exception("Prediction endpoint failed")

        raise HTTPException(
            status_code=500,
            detail="Internal inference error"
        ) from error


# Metrics endpoint
@app.get("/metrics")
async def get_metrics():

    return {
        "performance": metrics.get_stats(),
        "cache": prediction_cache.get_stats()
    }


# Model health endpoint
@app.get("/health")
async def health():

    return {
        "model_loaded": model_manager.is_loaded,
        "status": (
            "ready"
            if model_manager.is_loaded
            else "not_ready"
        )
    }
