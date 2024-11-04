from flask import Flask, request, jsonify
from src.data_extraction.pdf_processor import process_pdf
from src.data_extraction.excel_processor import process_excel
from src.data_mapping.template_key_matcher import match_template
from src.data_mapping.json_generator import generate_json
from src.utils.logger import logger
import os
import tempfile
import json


app = Flask(__name__)
@app.route('/')
def home():
    return "App service is running"

@app.route('/process-file', methods=['POST'])
def process_file():
    try:

        # Ensure a file is provided
        if 'file' not in request.files:
            logger.warning("No file part in the request")
            return jsonify({"error": "No file part"}), 400

        file = request.files['file']
        # Check if the file is empty
        if file.filename == '':
            logger.warning("No selected file")
            return jsonify({"error": "No selected file"}), 400

        # Save the uploaded file
        # Create a temporary directory and save the file there
        temp_dir = tempfile.gettempdir()  # Gets the temporary directory for the current OS
        file_path = os.path.join(temp_dir, file.filename)  # Combine path for cross-platform compatibility
        file.save(file_path)
        # Process the file based on its extension
        if file.filename.endswith(".pdf"):
            extracted_data = process_pdf(file_path)
        elif file.filename.endswith(".xlsx"):
            logger.info("xlsx file")
            extracted_data = process_excel(file_path)
        else:
            logger.warning(f"Unsupported file format: {file.filename}")
            return jsonify({"error": "Unsupported file format"}), 400
        templates = [
            {"template": "Name: {name}, Month: {month}, Amount: {amount}"},
            {"template": "Customer: {name}, Billing Month: {month}, Total: {amount}"}
            # Add more template strings as needed
        ]
        logger.info("Input Data: %s", json.dumps(extracted_data, indent=4))
        '''
        if isinstance(extracted_data, list):
            results = []
            for item in extracted_data:
                logger.info("Input item: %s"+item["Name"])
                # Assuming each item is a dictionary with the expected keys
                if isinstance(item, dict) and all(key in item for key in ["Name", "Month", "Amount"]):
                    logger.info("11")
                    for template in templates:
                        filled_template = template.format(
                            name=item["Name"],
                            month=item["Month"],
                            amount=item["Amount"]
                        )
                        results.append(filled_template)
            # Optionally log or process results here
            logger.info("Processed list Results: %s", results)
        elif isinstance(extracted_data, dict):
            # Handle the case where extracted_data is a single dictionary
            for template in templates:
                filled_template = template.format(
                    name=extracted_data["name"],
                    month=extracted_data["month"],
                    amount=extracted_data["amount"]
                )
                logger.info("Processed Result: %s", filled_template)

        else:
            logger.error("Unexpected extracted data structure: %s", extracted_data)
            return jsonify({"error": "Invalid data structure"}), 400
        '''
        # Assuming templates are pre-defined
        template = match_template(extracted_data, templates)
        if not template:
            logger.warning("No matching template found for the extracted data")
            return jsonify({"error": "No matching template found"}), 400

        json_output = generate_json(extracted_data)
        return jsonify({"result": json_output})


    except Exception as e:
        error_message = str(e)  # Get the exception message as a string
        logger.error(f"Error in file processing API: {error_message}", exc_info=True)  # Log the stack trace
        return jsonify({"error": "Internal Server Error", "exception": error_message}), 500


if __name__ == '__main__':
    app.run(debug=True)
