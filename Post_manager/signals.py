import hashlib
import hmac
import uuid

from django.utils.text import slugify
from django.conf import settings
from Post_manager.models import Categories

def ensure_default_category(sender, **kwargs):
    if sender.name == "Post_manager":
        Categories.objects.get_or_create(
            id=1,
            defaults={
                "category_name": "random",
                "slug": "random",
                "is_active": True
            }
        )

def build_slug(instance, **_):
    print("BUILD_SLUG SIGNAL FIRED")
    print("CURRENT SLUG:", repr(instance.slug))

    if not instance.slug:
        value = f"{instance.title}-{uuid.uuid4().hex[:8]}"
        print("BEFORE SLUGIFY:", value)

        instance.slug = slugify(value)

        print("AFTER SLUGIFY:", instance.slug)

def delete_image(instance, **_):
    if instance.article_image:
        instance.article_image.delete(save=False)

def build_poster_id(instance, **_):
    anon_token = getattr(instance, "_anon_token", None)

    if anon_token is None or instance.poster_id:
        return

    fingerprint = hmac.new(
        settings.SECRET_KEY.encode(),
        anon_token.encode(),
        hashlib.sha256,
    ).hexdigest()

    poster_id = hmac.new(
        settings.SECRET_KEY.encode(),
        f"{fingerprint}:{instance.category_id}".encode(),
        hashlib.sha256,
    ).hexdigest()[:12].upper()

    instance.poster_id = poster_id