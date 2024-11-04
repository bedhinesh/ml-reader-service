from src.utils.logger import logger

def generate_json(extracted_data):
    try:
        # Create a list to hold each generated JSON object
        json_list = []
        logger.debug(f"Extracted data: {extracted_data}")

        for item in extracted_data:
            # Create a JSON output based on the template for each item
            json_output = {key: item.get(value, "") for key, value in template.items()}
            json_list.append(json_output)

        # Convert the list of JSON objects to a JSON formatted string
        return json_list  # Return the list of JSON objects directly

    except Exception as e:
        logger.error(f"Error generating JSON: {e}")
        raise

# Example usage
extracted_data = [
    {'Name': 'DTH', 'Month': 'September', 'Amount': 100},
    {'Name': 'Cell', 'Month': 'October', 'Amount': 100}
]

# Assuming template is defined like this
template = {
    'name': 'Name',
    'month': 'Month',
    'amount': 'Amount'
}

#json_output = generate_json(extracted_data)

# Convert to a formatted JSON string for display
#formatted_json = json.dumps(json_output, indent=4)
#print(formatted_json)
