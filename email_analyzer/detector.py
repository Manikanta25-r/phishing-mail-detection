import re
from urllib.parse import urlparse

# These are simple warning signs, not proof that a message is malicious.
SUSPICIOUS_KEYWORDS = [
    "urgent", "verify your account", "password", "account suspended",
    "click immediately", "limited time", "wire transfer", "payment failed",
    "claim your prize", "update your details", "confirm your identity",
]

URL_PATTERN = re.compile(r"""https?://[^\s<>'"]+""", re.IGNORECASE)


def find_urls(text):
    """Return web links found in a piece of text."""
    return URL_PATTERN.findall(text or "")


def analyze_email(email_data):
    """Apply beginner-friendly rules and explain why an email was flagged."""
    sender = email_data.get("sender", "")
    subject = email_data.get("subject", "")
    body = email_data.get("body", "")
    full_text = f"{subject} {body}".lower()

    reasons = []
    score = 0

    if sender.strip() in ("", "Unknown"):
        reasons.append("Sender information is missing.")
        score += 1

    if "@" not in sender:
        reasons.append("Sender address does not look like a normal email address.")
        score += 2

    matched_keywords = [word for word in SUSPICIOUS_KEYWORDS if word in full_text]
    if matched_keywords:
        reasons.append("Suspicious wording found: " + ", ".join(matched_keywords[:5]) + ".")
        score += min(len(matched_keywords), 3)

    urls = find_urls(body)
    unusual_urls = []
    for url in urls:
        host = urlparse(url).hostname or ""
        if host.lower().startswith("xn--") or re.search(r"\d+\.\d+\.\d+\.\d+", host):
            unusual_urls.append(url)

    if unusual_urls:
        reasons.append("A link uses an IP address or an internationalized domain name.")
        score += 2

    if len(urls) >= 4:
        reasons.append(f"The message contains many links ({len(urls)}).")
        score += 1

    if score >= 3:
        status = "Suspicious"
    elif score == 0:
        status = "Legitimate"
        reasons.append("No basic warning signs were found. This is not a guarantee that the email is safe.")
    else:
        status = "Inconclusive"
        reasons.append("Some warning signs were found, but there is not enough evidence for a strong conclusion.")

    return {
        **email_data,
        "status": status,
        "score": score,
        "reasons": reasons,
        "urls": urls,
    }
