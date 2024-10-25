File Ingestion: Handles both PDF and Excel files using appropriate libraries.
Template Matching: Uses similarity algorithms to match the correct template.
Data Mapping & JSON: Converts extracted data into a predefined JSON structure.
Logging: Logs errors and information to an external file.
Error Handling: Catches and logs exceptions to prevent system crashes.
Extensible: Easy to add more templates and extend functionality.
ML: Scikit-learn is used to match the template using similarity checks.

# Invoice Data Extraction API

This project automates the extraction of order invoice data from PDFs and Excel files into a predefined JSON format. It uses Python, Flask, and machine learning techniques to handle various invoice formats with OCR and template matching.

## Features
- Automated data extraction from PDFs using OCR.
- Extraction from Excel files.
- Template matching for various invoice formats.
- Mapping data to predefined JSON structure.
- Error handling and logging.
- Environment-based configuration (development, production).
  
## Prerequisites
- Python 3.8+
- [Tesseract-OCR](https://github.com/tesseract-ocr/tesseract)

## Installation
1. Clone the repository:
   bash
   git clone <repo-url>
   cd <repo-folder>
