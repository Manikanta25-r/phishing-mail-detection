import io
import unittest

from email_analyzer.email_reader import read_uploaded_email


class EmailReaderTests(unittest.TestCase):
    def test_reads_eml_headers_and_body(self):
        raw = (
            b"From: sender@example.com\r\n"
            b"To: receiver@example.com\r\n"
            b"Subject: Hello\r\n"
            b"Content-Type: text/plain; charset=utf-8\r\n\r\n"
            b"Message body"
        )
        uploaded = io.BytesIO(raw)
        uploaded.filename = "message.eml"
        result = read_uploaded_email(uploaded, ".eml")
        self.assertEqual(result["sender"], "sender@example.com")
        self.assertIn("Message body", result["body"])

    def test_reads_txt_with_headers(self):
        uploaded = io.BytesIO(
            b"From: sender@example.com\nSubject: Plain text\n\nHello"
        )
        uploaded.filename = "message.txt"
        result = read_uploaded_email(uploaded, ".txt")
        self.assertEqual(result["subject"], "Plain text")
        self.assertEqual(result["body"], "Hello")

    def test_reads_txt_without_headers(self):
        uploaded = io.BytesIO(b"Just a message body")
        uploaded.filename = "body.txt"
        result = read_uploaded_email(uploaded, ".txt")
        self.assertEqual(result["sender"], "Unknown")
        self.assertEqual(result["body"], "Just a message body")


if __name__ == "__main__":
    unittest.main()
