from pydantic import BaseModel, Field

class PredictRequest(BaseModel):
    text: str = Field(..., description="User input text", min_length=1)

class PredictResponse(BaseModel):
    intent: str = Field(..., description="Predicted intent")

class ModelUpdateRequest(BaseModel):
    model_id: str = Field(..., description="New Model ID")

class ModelUpdateResponse(BaseModel):
    message: str = Field(..., description="Status message")
    old_model_id: str
    new_model_id: str

class ErrorResponse(BaseModel):
    code: str
    message: str
