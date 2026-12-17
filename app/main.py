"""FastAPI web service that serves house price predictions."""
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.schemas import HouseFeatures, PredictionResponse

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "model" / "model.joblib"
INDEX_HTML = BASE_DIR / "static" / "index.html"

ml = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    bundle = joblib.load(MODEL_PATH)
    ml["model"] = bundle["model"]
    ml["features"] = bundle["features"]
    ml["model_name"] = bundle["model_name"]
    yield
    ml.clear()


app = FastAPI(
    title="California House Price API",
    description="Predicts median house value from 1990 California census features.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(INDEX_HTML)


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": "model" in ml}


@app.post("/predict", response_model=PredictionResponse)
def predict(features: HouseFeatures):
    if "model" not in ml:
        raise HTTPException(status_code=503, detail="Model not loaded")
    X = pd.DataFrame([features.to_row()], columns=ml["features"])
    pred = float(ml["model"].predict(X)[0])
    return PredictionResponse(
        predicted_price=round(pred * 100_000, 2),
        model_name=ml["model_name"],
    )