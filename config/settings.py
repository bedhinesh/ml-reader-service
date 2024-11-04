import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    FILE_INPUT_FOLDER = os.getenv("FILE_INPUT_FOLDER", "/data/invoices/")
    FILE_OUTPUT_FOLDER = os.getenv("FILE_OUTPUT_FOLDER", "/data/output/")
    LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", r"c:/ramesh/python-ws/logs/data-log.log")
    PDF_OCR_ENABLED = os.getenv("PDF_OCR_ENABLED", "True").lower() == 'true'

settings = Settings()
    