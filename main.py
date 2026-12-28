

from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("house_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# Create FastAPI application
app = FastAPI(title="Bengaluru House Price Prediction API")


class HouseDetails(BaseModel):
    location: str
    total_sqft: float
    bhk: int
    bath: int
    balcony: int


@app.get("/")
def home():
    return {
        "message": "Bengaluru House Price Prediction API is running!"
    }


@app.post("/predict")
def predict_price(data: HouseDetails):

    input_data = pd.DataFrame(
        [[0] * len(model_columns)],
        columns=model_columns
    )

    input_data.loc[0, "total_sqft"] = data.total_sqft
    input_data.loc[0, "bhk"] = data.bhk
    input_data.loc[0, "bath"] = data.bath
    input_data.loc[0, "balcony"] = data.balcony

    location_column = "location_" + data.location

    if location_column not in model_columns:
        return {"error": "Location not available in the trained model"}

    input_data.loc[0, location_column] = 1

    prediction = model.predict(input_data)[0]

    return {
        "location": data.location,
        "predicted_price_lakhs": round(float(prediction), 2)
    }
