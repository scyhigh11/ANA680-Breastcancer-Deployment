import unittest
from app import app
from schema import FEATURES

class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        for feature in FEATURES:
            self.assertIn(feature.encode(), response.data)

    def test_health(self):
        self.assertEqual(self.client.get("/health").json["status"], "ok")

    def test_low_measurements(self):
        response = self.client.post("/", data=dict.fromkeys(FEATURES, "1"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Benign (class 2)", response.data)

    def test_high_measurements(self):
        response = self.client.post("/", data=dict.fromkeys(FEATURES, "10"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Malignant (class 4)", response.data)

    def test_invalid_input(self):
        for value in ["0", "11", "abc", "1.5", ""]:
            fields = dict.fromkeys(FEATURES, "1")
            fields[FEATURES[0]] = value
            response = self.client.post("/", data=fields)
            self.assertEqual(response.status_code, 400)

    def test_missing_input(self):
        self.assertEqual(self.client.post("/", data={}).status_code, 400)

if __name__ == "__main__":
    unittest.main()
