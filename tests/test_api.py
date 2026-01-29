import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from service.api.main import app

client = TestClient(app, raise_server_exceptions=False)

def test_predict_endpoint():
    with patch("service.core.model.model_service.predict") as mock_predict:
        mock_predict.return_value = "紧急"
        
        response = client.post("/api/v1/predict", json={"text": "help me"})
        
        assert response.status_code == 200
        assert response.json() == {"intent": "紧急"}
        mock_predict.assert_called_with("help me")

def test_predict_validation_error():
    response = client.post("/api/v1/predict", json={}) # Missing text
    assert response.status_code == 422
    assert response.json()["code"] == "VALIDATION_ERROR"

def test_reload_model_endpoint():
    with patch("service.core.model.model_service.update_model") as mock_update:
        # Initial model ID check
        with patch("service.core.model.model_service.model_id", "old-id"):
            response = client.post("/api/v1/model/reload", json={"model_id": "new-id"})
            
            assert response.status_code == 200
            data = response.json()
            assert data["message"] == "Model updated successfully."
            assert data["old_model_id"] == "old-id"
            assert data["new_model_id"] == "new-id"
            
            mock_update.assert_called_with("new-id")

def test_global_exception_handler():
    with patch("service.core.model.model_service.predict") as mock_predict:
        mock_predict.side_effect = Exception("Boom")
        
        response = client.post("/api/v1/predict", json={"text": "crash"})
        
        assert response.status_code == 500
        assert response.json()["code"] == "INTERNAL_ERROR"
