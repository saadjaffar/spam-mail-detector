import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app

class TestSpamMailApp(unittest.TestCase):

    def setUp(self):
        """Set up Flask test client before each test"""
        self.client = app.test_client()
        app.testing = True

    def test_home_page_loads(self):
        """Test 1: Home page should return HTTP 200"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        print("PASS: Home page loaded successfully")

    def test_spam_message_prediction(self):
        """Test 2: Spam message should get a valid response"""
        response = self.client.post('/predict', data={
            'message': 'Congratulations! You have won 1 million dollars. Call now!'
        })
        self.assertIn(response.status_code, [200, 302])
        print("PASS: Spam prediction returned valid response")

    def test_ham_message_prediction(self):
        """Test 3: Normal message should get a valid response"""
        response = self.client.post('/predict', data={
            'message': 'Hey are you coming to university tomorrow morning?'
        })
        self.assertIn(response.status_code, [200, 302])
        print("PASS: Ham prediction returned valid response")

if __name__ == '__main__':
    unittest.main(verbosity=2)