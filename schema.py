from pydantic import BaseModel, Field
from enum import Enum


class AddictionStatus(int, Enum):
    addicted = 1
    not_addicted = 0


class EyeProblemPredictionRequest(BaseModel):
    age: int = Field(..., gt=0, description="Age of the person")
    hours: int = Field(..., ge=0, description="Daily screen time in hours")
    addiction_status: AddictionStatus


class EyeProblemPredictionResponse(BaseModel):
    prediction: str