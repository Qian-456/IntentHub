from fastapi import APIRouter, HTTPException, Depends
from service.api.schemas import PredictRequest, PredictResponse, ModelUpdateRequest, ModelUpdateResponse
from service.core.model import model_service, ModelService
from service.core.logger import logger

router = APIRouter()

@router.post("/predict", response_model=PredictResponse, summary="Predict Intent")
async def predict(request: PredictRequest):
    """
    Predict intent from text using the configured model.
    """
    # The global exception handler will catch any unhandled exceptions
    intent = model_service.predict(request.text)
    return PredictResponse(intent=intent)

@router.post("/model/reload", response_model=ModelUpdateResponse, summary="Hot Reload Model")
async def reload_model(request: ModelUpdateRequest):
    """
    Update the underlying model ID without restarting the service.
    """
    old_model = model_service.model_id
    if request.model_id == old_model:
        return ModelUpdateResponse(
            message="Model ID is the same, no update performed.",
            old_model_id=old_model,
            new_model_id=old_model
        )
    
    model_service.update_model(request.model_id)
    return ModelUpdateResponse(
        message="Model updated successfully.",
        old_model_id=old_model,
        new_model_id=request.model_id
    )
