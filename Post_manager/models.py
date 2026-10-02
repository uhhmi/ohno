from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify

from .pathfinders import image_path

# Create your models here.

import secrets
import time


def to_base36(number):
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    while number:
        number, remainder = divmod(number, 36)
        result = chars[remainder] + result

    return result or "0"


def generate_poster_id(prefix):
    timestamp = to_base36(int(time.time())).upper()
    random_part = secrets.token_hex(3).upper()

    return f"{prefix}{timestamp}{random_part}"[:12]

def generate_article_poster_id():
    return generate_poster_id("A")


def generate_comment_poster_id():
    return generate_poster_id("C")

class Categories(models.Model):

    category_name = models.CharField(max_length=40, unique=True)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Articles Category'
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.category_name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.category_name

class Article(models.Model):

    category = models.ForeignKey(Categories, default=1, on_delete=models.PROTECT)
    poster_id = models.CharField(
        max_length=12,
        editable=False,
        db_index=True,
        default=generate_article_poster_id
    )
    title = models.CharField(max_length=100)
    content = models.TextField()
    published = models.BooleanField(default=True)
    article_image = models.ImageField(
        upload_to=image_path, 
        validators= [
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"], 
                message="Formato de imagen invalido"
            )
        ]
    )
    article_date = models.DateTimeField(auto_now_add=True, editable=False)
    slug = models.SlugField(unique=True, max_length=255, editable=False)

    def __str__(self):
        return self.title

class Comment(models.Model):
    
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    poster_id = models.CharField(
        max_length=12,
        editable=False,
        db_index=True,
        default=generate_comment_poster_id
    )

    content = models.TextField()

    comment_image = models.ImageField(
        upload_to=image_path,
        null=True,
        blank=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"],
                message="Formato de imagen invalido"
            )
        ]
    )

    comment_date = models.DateTimeField(
        auto_now_add=True,
        editable=False
    )

    references = models.ManyToManyField(
        "self",
        symmetrical=False,
        blank=True,
        related_name="referenced_by"
    )

    def __str__(self):
        return self.poster_id
