import re
import json
from fuzzywuzzy import fuzz  # Ensure you have fuzzywuzzy installed
from src.utils.logger import logger

def match_template(extracted_data, templates):
    # Ensure extracted_data is a list of dictionaries
    if not isinstance(extracted_data, list):
        logger.error("Expected extracted_data to be a list, but got: {}".format(type(extracted_data)))
        return None

    for data in extracted_data:
        if not isinstance(data, dict):
            logger.error("Expected each item in extracted_data to be a dictionary, but got: {}".format(type(data)))
            continue  # Skip this item if it's not a dictionary

        # Normalize keys to lower case
        data_lower = {k.lower(): v for k, v in data.items()}
        logger.debug(f"Normalized extracted data: {data_lower}")

        for template in templates:
            # Extract the actual template string
            template_string = template.get("template")  # Get the template string using the key
            logger.debug(f"Matching against template: {template_string}")

            # Use regex to find all keys in the template
            template_keys = {key.lower() for key in re.findall(r'\{(.*?)\}', template_string)}
            logger.debug(f"Template keys: {template_keys}")

            # Check for any matching keys (case-insensitive)
            if template_keys.intersection(data_lower.keys()):
                logger.debug(f"Matching keys found in template: {template_keys}")

                # Create a JSON object using the template keys and extracted data
                json_output = {}
                for key in template_keys:
                    # Retrieve the value using the original key from extracted data
                    matched_key = next((k for k in data.keys() if k.lower() == key), None)
                    json_output[key] = data[matched_key] if matched_key else None  # Handle missing keys

                logger.debug(f"Generated JSON output: {json_output}")

                # Convert the dictionary to JSON string
                json_result = json.dumps(json_output, indent=4)

                # Calculate a similarity score
                score = fuzz.ratio(template_string.lower(), json_output_to_string(json_output).lower())
                logger.debug(f"Score for template '{template_string}': {score}")

                # Define a threshold for matching
                if score > 50:  # Adjust this threshold based on your needs
                    logger.info(f"Matched template: '{template_string}' with score: {score}")
                    return json_result  # Return the JSON formatted string

    logger.info("No matching template found.")
    return None  # If no match found

def json_output_to_string(json_output):
    """ Convert JSON output to a formatted string for comparison with template """
    return ", ".join(f"{key.capitalize()}: {value}" for key, value in json_output.items() if value is not None)

# Sample extracted data and templates
extracted_data = [
    {'Name': 'DTH', 'Month': 'September', 'Amount': 100},
    {'Name': 'Cell', 'Month': 'October', 'Amount': 100}
]

templates = [
    {"template": "Name: {name}, Month: {month}, Amount: {amount}"},
    {"template": "Customer: {name}, Billing Month: {month}, Total: {amount}"}
]

# Call the function with extracted_data
#matched_template_json = match_template(extracted_data, templates)
#print(f"Matched Template JSON: {matched_template_json}")
