import os
import uuid

from django.utils.text import slugify

def image_path(instance, filename):
    _, ext = os.path.splitext(filename)
    slug = slugify(instance.title)[:50]
    return f"images/{instance.poster_id}/{slug}-{uuid.uuid4().hex[:8]}{ext.lower()}"
