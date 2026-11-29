MIN_LENGTH = 8


def validate_password(password):
    errors = []
    if len(password) < MIN_LENGTH:
        errors.append("too short")

    return errors


def is_valid_password(password):
    pass