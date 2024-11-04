import logging
import os

from config.settings import settings



def setup_logger():
    logger = logging.getLogger("data-logs")
    logger.setLevel(logging.INFO)

    # Ensure the log directory exists
    log_dir = os.path.dirname(settings.LOG_FILE_PATH)
    if not os.path.exists(log_dir):
        try:
            os.makedirs(log_dir)  # Create the directory if it does not exist
        except Exception as e:
            print(f"Error creating log directory: {e}")  # Log to console for debugging

    # Create a file handler
    try:
        file_handler = logging.FileHandler(settings.LOG_FILE_PATH)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)

        # Clear existing handlers to prevent duplicate logs
        logger.handlers.clear()
        logger.addHandler(file_handler)
    except Exception as e:
        print(f"Error setting up logging: {e}")  # Log to console for debugging

    return logger

logger = setup_logger()
logger.info("Logger is set up and ready to log!")
