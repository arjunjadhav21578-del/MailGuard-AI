import re

# Common phishing keywords
SUSPICIOUS_KEYWORDS = [
    "verify", "verification", "login", "log in", "password",
    "urgent", "click", "bank", "account", "confirm",
    "security", "invoice", "payment", "gift", "winner",
    "limited", "update", "expire", "expired", "suspended",
    "unlock", "credential", "bitcoin", "crypto", "refund",
    "claim", "reset", "authentication", "alert"
]


def extract_urls(text):
    """
    Extract all URLs from email text.
    """
    pattern = r"(https?://\S+|www\.\S+)"
    return re.findall(pattern, text)


def find_keywords(text):
    """
    Find suspicious keywords in email.
    """
    text = text.lower()

    found = []

    for word in SUSPICIOUS_KEYWORDS:
        if word in text:
            found.append(word)

    return list(set(found))


def email_statistics(text):
    """
    Calculate email statistics.
    """
    urls = extract_urls(text)

    stats = {
        "Characters": len(text),
        "Words": len(text.split()),
        "URLs": len(urls),
        "Lines": len(text.splitlines())
    }

    return stats


def calculate_risk(probability, keyword_count, url_count):
    """
    Calculate phishing risk level.
    """

    score = probability

    score += keyword_count * 0.02
    score += url_count * 0.05

    score = min(score, 1.0)

    if score >= 0.85:
        return "HIGH", score

    elif score >= 0.60:
        return "MEDIUM", score

    return "LOW", score


def get_risk_color(level):

    if level == "HIGH":
        return "#ff4b4b"

    elif level == "MEDIUM":
        return "#ffae42"

    return "#00cc66"