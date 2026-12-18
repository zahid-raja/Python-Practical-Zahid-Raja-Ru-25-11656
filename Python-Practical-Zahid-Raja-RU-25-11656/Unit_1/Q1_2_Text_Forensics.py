"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 1
Question     : Q1.2 – Text Forensics & Password Policy Auditor
"""

import re
from collections import Counter


def analyze_text(text: str) -> dict:
    """Perform basic forensic analysis on a given block of text."""
    # Extract words (case-insensitive)
    words = re.findall(r"[A-Za-z]+", text.lower())
    word_freq = Counter(words)

    # Extract sentences
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]

    # Extract emails and IP addresses if present
    emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
    ip_addresses = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text)

    return {
        "total_characters": len(text),
        "total_words": len(words),
        "unique_words": len(set(words)),
        "total_sentences": len(sentences),
        "top_5_words": word_freq.most_common(5),
        "emails_found": emails,
        "ip_addresses_found": ip_addresses,
    }


def audit_password(password: str) -> dict:
    """Audit a password against security policy rules."""
    rules = {
        "min_length_8": len(password) >= 8,
        "has_uppercase": bool(re.search(r"[A-Z]", password)),
        "has_lowercase": bool(re.search(r"[a-z]", password)),
        "has_digit": bool(re.search(r"\d", password)),
        "has_special_char": bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password)),
        "no_whitespace": not bool(re.search(r"\s", password)),
    }

    score = sum(rules.values())
    if score == 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {"password": password, "score": f"{score}/6", "strength": strength, "rules": rules}


if __name__ == "__main__":
    sample_text = (
        "Alert! Unauthorized login attempt detected from 192.168.1.45. "
        "Please contact admin@university.edu immediately. "
        "Security team reviewed the login attempt and blocked the IP 10.0.0.12. "
        "Contact support@university.edu for further forensics details."
    )

    print("=== TEXT FORENSICS REPORT ===")
    report = analyze_text(sample_text)
    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\n=== PASSWORD POLICY AUDIT ===")
    sample_passwords = ["abc123", "SecurePass9", "Zahid@2026!", "Pass with space1!"]
    for pwd in sample_passwords:
        result = audit_password(pwd)
        print(f"Password: {result['password']:<20} | Score: {result['score']} | Strength: {result['strength']}")
