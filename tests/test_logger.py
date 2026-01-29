import os
import shutil
from service.core.logger import LoggerManager
from loguru import logger

def test_logger_setup():
    log_dir = "test_logs"
    if os.path.exists(log_dir):
        shutil.rmtree(log_dir)
        
    LoggerManager.setup(log_dir=log_dir, level="DEBUG")
    
    logger.info("Test info message")
    logger.error("Test error message")
    
    assert os.path.exists(log_dir)
    assert os.path.exists(os.path.join(log_dir, "app.log"))
    assert os.path.exists(os.path.join(log_dir, "error.log"))
    
    # Cleanup
    # Note: loguru keeps file handles open, so cleanup might fail on Windows if not handled carefully.
    # For this test, we might just leave them or try to remove handler.
    logger.remove()
    # shutil.rmtree(log_dir, ignore_errors=True) 
