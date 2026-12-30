# Phishing Mail Detection

A beginner-friendly Python and Flask project that analyzes multiple email files using simple, explainable rules.

## Features

- Upload multiple `.eml` and `.txt` files in one batch.
- Extract sender, recipient, subject, date, and message body.
- Check for missing or unusual sender information, suspicious wording, and unusual links.
- Show a dashboard with result counts and color-coded categories.
- Download the current analysis as a CSV report.
- Includes sample email files and basic unit tests.

## Result categories

- **Suspicious (red):** several warning signs were found.
- **Inconclusive (brown):** there is not enough evidence for a strong conclusion.
- **Legitimate (green):** no warning signs were found by the basic checks. This is only a rule-based estimate, not proof that the message is safe.

This is an educational prototype, not a production security product. Rule-based checks can produce false positives and false negatives. Do not open links or attachments just because this tool did not flag an email.

## Requirements

- Python 3.10 or newer
- VS Code (recommended)
- Internet connection only to install Flask

## Setup in VS Code (Windows PowerShell)

1. Extract the ZIP file.
2. In VS Code, choose **File → Open Folder** and select the extracted `phishing_mail_detection` folder.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

5. Install the dependency without activating the environment (avoids PowerShell execution-policy issues):

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

6. Start the application:

   ```powershell
   .\.venv\Scripts\python.exe app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser.

## How to use

1. Select one or more `.eml` or `.txt` files.
2. Click **Analyze selected emails**.
3. Review the result category and reasons.
4. Click **Download CSV report** to save the current results.

The results are kept in application memory while the server is running. Restarting the app clears them. The app does not connect to an email account or send email data to an external service.

## Run the tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Project structure

```text
phishing_mail_detection/
├── app.py
├── email_analyzer/
│   ├── __init__.py
│   ├── email_reader.py
│   ├── detector.py
│   └── report_generator.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── sample_emails/
│   ├── welcome.eml
│   ├── account_warning.eml
│   └── newsletter.txt
├── tests/
│   └── test_detector.py
├── uploads/
├── reports/
├── requirements.txt
└── README.md
```

## Current limitations

- Supports `.eml` and `.txt` only.
- Uses basic keyword and URL heuristics, not machine learning.
- Does not verify sender authentication (SPF, DKIM, or DMARC).
- Does not follow links, inspect attachments, or connect to mailboxes.
- Results are temporary and reset when the app restarts.
