from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils.text import slugify
from .pathfinders import image_path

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

    category = models.ForeignKey(Categories, default=1, on_delete=models.PROTECT)
    poster_id = models.CharField(max_length=12, editable=False, db_index=True)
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
    article_date = models.DateField(auto_now_add=True, editable=False)
    edit_date = models.DateField(auto_now=True, editable=True)
    slug = models.SlugField(unique=True, max_length=255, editable=False)

    def __str__(self):
        return self.title

class Comment(models.Model):
    article = models.ForeignKey(Article, blank=False, null=False, on_delete=models.CASCADE) 
    to = models.ForeignKey("self", blank=True, null=False, on_delete=models.CASCADE)
    poster_id = models.CharField(max_length=12, editable=False, db_index=True)
    content = models.TextField()
    comment_image = models.ImageField(
        upload_to="pathfinder",
        null=True,
        blank=True,
        validators= [
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"], 
                message="Formato de imagen invalido"
            )
        ]
    )