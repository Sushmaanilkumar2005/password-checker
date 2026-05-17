import re

def load_common_passwords():
    try:
        with open("common_passwords.txt", "r") as f:
            return set(p.strip() for p in f.readlines())
    except:
        return set()

common_passwords = load_common_passwords()

def check_password_strength(password):
    score = 0
    suggestions = []

    # Length check
    if len(password) >= 8:
        score += 2
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Include numbers")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2
    else:
        suggestions.append("Add special characters")

    # Common password check
    if password.lower() in common_passwords:
        score = 0
        suggestions.append("Avoid common passwords")

    # Pattern check
    if "123" in password or "abc" in password.lower():
        score -= 1
        suggestions.append("Avoid simple patterns like 123 or abc")

    return score, suggestions

def get_strength_label(score):
    if score <= 2:
        return "Weak"
    elif score <= 5:
        return "Medium"
    else:
        return "Strong"