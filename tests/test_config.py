import os
import pytest
from pydantic import ValidationError

# Set env vars before importing config to test loading
os.environ["DASHSCOPE_API_KEY"] = "sk-test-key"
os.environ["MODEL_ID"] = "qwen-test"

from service.core.config import settings, Settings

def test_settings_load():
    # Instantiate Settings directly to test loading from current env
    test_settings = Settings()
    assert test_settings.DASHSCOPE_API_KEY == "sk-test-key"
    assert test_settings.MODEL_ID == "qwen-test"
    assert test_settings.PROJECT_NAME == "IntentHub Service"

def test_missing_api_key():
    # Unset to test validation
    original_key = os.environ.get("DASHSCOPE_API_KEY")
    if "DASHSCOPE_API_KEY" in os.environ:
        del os.environ["DASHSCOPE_API_KEY"]
    
    try:
        # 强制指定一个不存在的 env_file，防止从本地 .env 读取
        with pytest.raises(ValidationError):
            Settings(_env_file=None)
    finally:
        # Restore
        if original_key:
            os.environ["DASHSCOPE_API_KEY"] = original_key

def test_model_id_default():
    # Test default model ID if not set (or if we want to enforce it)
    # Actually, let's see if we want a default. The original code has a hardcoded ID.
    # We should probably allow overriding it.
    pass
