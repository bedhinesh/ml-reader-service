from fuzzywuzzy import fuzz
from src.utils.logger import logger

def match_template(extracted_data, templates):
    for template in templates:
        # Create a string representation of the extracted data

        extracted_str = template.format(
            Name=extracted_data["Name"],
            Month=extracted_data["Month"],
            Amount=extracted_data["Amount"]
        )

        # Calculate similarity score
        score = fuzz.ratio(template, extracted_str)

        # Define a threshold for matching
        if score > 80:  # You can adjust this threshold based on your needs
            return template  # Return the matching template

    return None  # If no match found
