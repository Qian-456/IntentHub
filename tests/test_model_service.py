import pytest
from unittest.mock import patch, MagicMock
from service.core.model import ModelService
from service.core.config import settings

@pytest.fixture
def model_service():
    return ModelService()

@patch("dashscope.Generation.call")
def test_predict(mock_call, model_service):
    # Mock response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.output.choices = [MagicMock(message=MagicMock(content="紧急"))]
    mock_call.return_value = mock_response

    result = model_service.predict("Test input")
    assert result == "紧急"
    
    # Verify call arguments
    mock_call.assert_called_once()
    call_args = mock_call.call_args
    assert call_args.kwargs['model'] == settings.MODEL_ID
    assert call_args.kwargs['api_key'] == settings.DASHSCOPE_API_KEY

def test_update_model(model_service):
    new_model_id = "new-model-id"
    model_service.update_model(new_model_id)
    assert model_service.model_id == new_model_id

@patch("dashscope.Generation.call")
def test_predict_after_update(mock_call, model_service):
    new_model_id = "updated-model-id"
    model_service.update_model(new_model_id)
    
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.output.choices = [MagicMock(message=MagicMock(content="Normal"))]
    mock_call.return_value = mock_response

    model_service.predict("Test input")
    
    # Verify it used the new model ID
    assert mock_call.call_args.kwargs['model'] == new_model_id
