import dashscope
from threading import Lock
from service.core.config import settings
from service.core.logger import logger

class ModelService:
    def __init__(self):
        self.model_id = settings.MODEL_ID
        self.api_key = settings.DASHSCOPE_API_KEY
        self._lock = Lock()
        logger.info(f"ModelService initialized with model: {self.model_id}")

    def predict(self, text: str) -> str:
        """
        调用 Dashscope API 进行意图识别
        """
        messages = [
            {"role": "system", "content": "你是一个意图识别专家。请仔细分析用户的输入文本，并识别其对应的意图类别（Intent）。只输出意图标签，不要输出其他内容。"},
            {"role": "user", "content": text},
        ]
        
        try:
            # Use lock only if reading model_id needs to be strictly consistent with updates
            # For a string assignment it is atomic, but good practice if we had more state.
            with self._lock:
                current_model = self.model_id

            logger.debug(f"Calling Dashscope with model {current_model} for input: {text}")
            
            response = dashscope.Generation.call(
                api_key=self.api_key,
                model=current_model,
                messages=messages,
                result_format="message",
                enable_thinking=False,
            )

            if response.status_code == 200:
                content = response.output.choices[0].message.content
                logger.info(f"Prediction success: {content}")
                return content
            else:
                error_msg = f"Dashscope API Error: {response.code} - {response.message}"
                logger.error(error_msg)
                raise Exception(error_msg)

        except Exception as e:
            logger.exception("Prediction failed")
            raise e

    def update_model(self, new_model_id: str):
        """
        热更新模型 ID
        """
        with self._lock:
            old_model = self.model_id
            self.model_id = new_model_id
            logger.info(f"Model updated from {old_model} to {new_model_id}")

# Singleton instance
model_service = ModelService()
