import unittest
from email_analyzer.detector import analyze_email


class DetectorTests(unittest.TestCase):
    def test_suspicious_email_is_flagged(self):
        email_data = {
            "file": "test.eml",
            "sender": "alerts@example.net",
            "recipient": "me@example.com",
            "subject": "URGENT verify your account",
            "date": "today",
            "body": "Your account suspended. Click immediately.",
        }
        result = analyze_email(email_data)
        self.assertEqual(result["status"], "Suspicious")

    def test_clean_email_is_classified_as_legitimate(self):
        email_data = {
            "file": "test.txt",
            "sender": "friend@example.com",
            "recipient": "me@example.com",
            "subject": "Hello",
            "date": "today",
            "body": "How are you?",
        }
        result = analyze_email(email_data)
        self.assertEqual(result["status"], "Legitimate")


if __name__ == "__main__":
    unittest.main()
