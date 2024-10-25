import json
from src.utils.logger import logger

def generate_json(extracted_data, template):
    try:
        json_output = {key: extracted_data.get(value, "") for key, value in template.items()}
        return json.dumps(json_output, indent=4)
    except Exception as e:
        logger.error(f"Error generating JSON: {e}")
        raise
