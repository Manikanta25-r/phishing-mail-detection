from email import policy
from email.parser import BytesParser, Parser
from pathlib import Path


def read_uploaded_email(uploaded_file, suffix):
    """Read one uploaded .eml or .txt file and return its basic details."""

    filename = Path(uploaded_file.filename).name

    if suffix == ".eml":
        raw_data = uploaded_file.read()
        message = BytesParser(policy=policy.default).parsebytes(raw_data)

        body = ""
        plain_part = message.get_body(preferencelist=("plain",))
        if plain_part:
            body = plain_part.get_content()
        elif not message.is_multipart():
            body = message.get_content()

        return {
            "file": filename,
            "sender": str(message.get("From", "Unknown")),
            "recipient": str(message.get("To", "Unknown")),
            "subject": str(message.get("Subject", "No Subject")),
            "date": str(message.get("Date", "Unknown")),
            "body": str(body),
        }

    # A TXT file may contain email headers, or it may be only a message body.
    content = uploaded_file.read().decode("utf-8", errors="replace")
    message = Parser(policy=policy.default).parsestr(content)

    has_headers = any(message.get(name) for name in ("From", "To", "Subject", "Date"))
    if has_headers:
        body = message.get_payload()
        if not isinstance(body, str):
            body = str(body)
        return {
            "file": filename,
            "sender": str(message.get("From", "Unknown")),
            "recipient": str(message.get("To", "Unknown")),
            "subject": str(message.get("Subject", "No Subject")),
            "date": str(message.get("Date", "Unknown")),
            "body": body.strip(),
        }

    return {
        "file": filename,
        "sender": "Unknown",
        "recipient": "Unknown",
        "subject": "No Subject",
        "date": "Unknown",
        "body": content,
    }
