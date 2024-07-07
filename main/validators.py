from django.core.exceptions import ValidationError

def validate_password_match(password1 , password2):
    if password1 and password2 and password1 != password2:
        raise ValidationError("Passwords don't match")