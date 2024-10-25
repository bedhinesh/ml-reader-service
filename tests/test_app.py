import unittest
from api.app import app

class TestInvoiceProcessor(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_process_pdf(self):
        with open("sample.pdf", "rb") as file:
            response = self.app.post('/process-file', data={'file': file})
            self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
