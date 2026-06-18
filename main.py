from fastapi import FastAPI
from model import predict_eye_problems
from schema import (
    EyeProblemPredictionRequest,
    EyeProblemPredictionResponse
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Eye Problem Prediction API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Development ke liye
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Eye Problem Prediction API is running."}


@app.post(
    "/predict",
    response_model=EyeProblemPredictionResponse
)
def predict_eye_problem(
    features: EyeProblemPredictionRequest
):
    prediction = predict_eye_problems(
        features.age,
        features.hours,
        features.addiction_status.value
    )

    return EyeProblemPredictionResponse(
        prediction=prediction
    )