import pandas as pd
from src.utils.logger import logger

def process_excel(file_path):
    try:
        df = pd.read_excel(file_path)
        return df.to_dict(orient="records")
    except Exception as e:
        logger.error(f"Error processing Excel {file_path}: {e}")
        raise
