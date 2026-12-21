
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Text for sentiment analysis"
    )


class PredictionResponse(BaseModel):

    label: str

    confidence: float

    latency_ms: float

    cached: bool
