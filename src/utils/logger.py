import logging
from config.settings import settings


def setup_logger():
    logger = logging.getLogger("invoice_processor")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(settings.LOG_FILE_PATH)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    return logger


logger = setup_logger()
