from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os

from fastapi.staticfiles import StaticFiles

app = FastAPI(title="ML House Predictor")

# Load the saved model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "ml", "model.pkl")
model = joblib.load(MODEL_PATH)

# input data
class HouseFeatures(BaseModel):
    sqft: float
    bedrooms: int
    age: float

@app.get("/api/health")
async def health_check():
    return {"status": "active", "message": "ML model loaded and ready"}

@app.post("/api/predict")
async def predict_price(features: HouseFeatures):
    input_data = np.array([[ features.sqft, features.bedrooms, features.age]])
    prediction = model.predict(input_data)

    predicted_price = round(prediction[0],2)

    return {
        "predicted_price_thousands": predict_price,
        "formatted_price": f"${predicted_price * 1000:,.2f}"
    }

app.mount("/", StaticFiles(directory="app/static", html=True), name="static")