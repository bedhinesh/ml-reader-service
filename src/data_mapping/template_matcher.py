from fuzzywuzzy import fuzz
from src.utils.logger import logger


def match_template(extracted_data, templates):
    for template in templates:
        try:
            for data in extracted_data:
                # Normalize data keys to lowercase
                data_lower = {k.lower(): v for k, v in data.items()}

                # Create a string representation of the extracted data
                extracted_str = f"Name: {data_lower.get('name', 'Unknown')}, Month: {data_lower.get('month', 'Unknown')}, Amount: {data_lower.get('amount', 0)}"

                print(f"extracted_str: {extracted_str}")
                print(f"template: {template}")

                # Calculate similarity score (use lowercased strings for comparison)
                score = fuzz.ratio(template.lower(), extracted_str.lower())

                print(f"Score: {score}")

                # Define a threshold for matching
                if score > 50:  # You can adjust this threshold based on your needs
                    return template  # Return the matching template
        except Exception as e:
            print(f"Error in match_template: {e}")
            logger.error(f"Unexpected error in match_template: {e}", exc_info=True)

    return None  # If no match found
