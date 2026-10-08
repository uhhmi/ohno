from django.core.exceptions import ValidationError


def validate_image_size(image):
    max_size = 5 * 1024 * 1024  # 5 MB

    if image.size > max_size:
        raise ValidationError("La imagen no puede superar los 5 MB.")