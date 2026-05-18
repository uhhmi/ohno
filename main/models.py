from django.db import models
from django.contrib.auth.models import AbstractUser
from .pathfinders import users_profile_pic_path
from django.utils.text import slugify
from django.core.validators import RegexValidator, FileExtensionValidator
from django.db.models.signals import pre_save
from django.dispatch import receiver

class User(AbstractUser):

    username = models.CharField(
        max_length=50, 
        unique=True, 
        validators=[RegexValidator(regex=r'^[A-Za-z0-9_]+$')]
    )
    profile_image = models.ImageField(
        null=True, blank=True, 
        upload_to=users_profile_pic_path, 
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png"], message="Formato de imagen invalido")]
    )
    email = models.EmailField(unique=True)
    slug = models.SlugField(unique=True,blank=True)
    
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_groups',
        blank=True,
        help_text="The groups this user belongs to. A user may belong to multiple groups. A group grants access to a set of permissions.",
    )

    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions', 
        blank=True,
        help_text="Specific permissions for this user.",
    )

@receiver(pre_save, sender=User)
def save_slug(sender, instance, **kwargs):
    if not instance.slug: 
        instance.slug = slugify(instance.username)

@receiver(pre_save, sender=User)
def old_img_deletion(sender, instance, **kwargs):
    if not instance.pk:
        return

    try:
        old_instance = User.objects.get(pk=instance.pk)
    except User.DoesNotExist:
        return

    old_img = old_instance.profile_image
    new_img = instance.profile_image

    if old_img and old_img != new_img:
        old_img.storage.delete(old_img.name)