from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password

def password_validator(password):
    try:
        validate_password(password)  # используем встроенные валидаторы Django
        return True
    except ValidationError as e:
        raise ValidationError(str(e))
