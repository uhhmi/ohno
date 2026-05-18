"""
  Article related models.
"""

import os
from main.models import User
from django.db import models
from django.core.validators import FileExtensionValidator
from django.dispatch import receiver
from django.utils.text import slugify
from django.db.models.signals import post_delete
from .pathfinders import articles_img_path

# Create your models here.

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

    author = models.ForeignKey(User, on_delete=models.PROTECT, related_name='articles')
    categories = models.ManyToManyField(to=Categories, blank=True, related_name='written_articles')
    title = models.CharField(max_length=100)
    content = models.TextField()
    published = models.BooleanField(default=True)
    article_image = models.ImageField(
        upload_to=articles_img_path, 
        null=True, 
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png"], message="Formato de imagen invalido")]
    )
    article_date = models.DateField(auto_now_add=True, editable=False)
    edit_date = models.DateField(auto_now=True, editable=True)
    slug = models.SlugField(unique=True, max_length=255, editable=False)

    def save_slug(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if os.path.isfile(self.article_image.path):
            os.remove(self.article_image.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.title

@receiver(post_delete, sender=Article)
def delete_article_image(sender, instance, **kwargs):
    image = instance.article_image
    if image:
        image.storage.delete(image.name)
