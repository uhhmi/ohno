import os
import uuid

from django.utils.text import slugify


def image_path(instance, filename):
    name, ext = os.path.splitext(filename)

    name = slugify(name)[:50]

    return f"images/{instance.poster_id}/{name}-{uuid.uuid4().hex[:8]}{ext.lower()}"
