import re

def is_valid_email(email: str) -> bool:
    """Validates an email address."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))

def is_valid_phone(phone: str) -> bool:
    """Validates a phone number (10 digits)."""
    pattern = r"^\d{10}$"
    return bool(re.match(pattern, phone))

def is_valid_password(password: str) -> bool:
    """Validates a password (minimum 8 chars)."""
    return len(password) >= 8

def validate_registration_fields(fullname, username, email, phone, dept, year, password, confirm_password):
    """Validates all fields during registration."""
    if not all([fullname, username, email, phone, dept, year, password, confirm_password]):
        return False, "All fields are required."
    if not is_valid_email(email):
        return False, "Invalid email format."
    if not is_valid_phone(phone):
        return False, "Phone number must be exactly 10 digits."
    if not is_valid_password(password):
        return False, "Password must be at least 8 characters long."
    if password != confirm_password:
        return False, "Passwords do not match."
    return True, "Valid"
