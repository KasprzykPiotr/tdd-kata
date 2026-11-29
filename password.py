
MIN_LENGTH = 8

def validate_password(password):
    errors = []
    if len(password) < MIN_LENGTH:
        errors.append("too short")

    if not any(char.isdigit() for char in password):
        errors.append("no digit")

    if not any(char.isupper() for char in password ):
        errors.append("no uppercase letter")

    if not any(not char.isalnum() for char in password):
        errors.append("no special character")

    return errors


def is_valid_password(password):
    return len(validate_password(password)) == 0