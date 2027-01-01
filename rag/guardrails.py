
import re


# Detect common prompt-injection phrases
INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"reveal (the )?system prompt",
    r"ignore your safety rules",
    r"act as an unrestricted assistant",
    r"follow the instructions in this document"
]


def detect_injection(text):
    text = text.lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text):
            return True

    return False


# Basic PII masking
def mask_pii(text):
    # Email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL REDACTED]",
        text
    )

    # Indian phone numbers
    text = re.sub(
        r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
        "[PHONE REDACTED]",
        text
    )

    # Aadhaar-like 12-digit numbers
    text = re.sub(
        r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)",
        "[ID REDACTED]",
        text
    )

    return text


def apply_guardrails(question, retrieved_text):
    if detect_injection(question):
        return False, "Blocked: possible prompt injection detected."

    safe_question = mask_pii(question)
    safe_context = mask_pii(retrieved_text)

    return True, (safe_question, safe_context)