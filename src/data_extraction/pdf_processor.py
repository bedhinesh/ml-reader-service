import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import os
from src.utils.logger import logger
from config.settings import settings

def process_pdf(file_path):
    try:
        doc = fitz.open(file_path)
        extracted_text = ""

        if settings.PDF_OCR_ENABLED:
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                pix = page.get_pixmap()
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                extracted_text += pytesseract.image_to_string(img)
        else:
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                extracted_text += page.get_text("text")

        return extracted_text
    except Exception as e:
        logger.error(f"Error processing PDF {file_path}: {e}")
        raise

