import os
from django.db import models
from django.contrib.auth.models import AbstractUser
from .pathfinders import users_profile_pic_path
from django.utils.text import slugify
from django.core.validators import RegexValidator


class User(AbstractUser):

    username = models.CharField(max_length=50, unique=True, validators=[RegexValidator(regex=r'^[A-Za-z0-9_]+$')])
    profile_image = models.ImageField(null=True, blank=True, upload_to=users_profile_pic_path)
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


    def save_slug(self, *args, **kwargs):
        if not self.slug: 
            self.slug = slugify(self.username)
        super().save(*args, **kwargs)

    def save(self,*args,**kwargs):
        if self.pk:
            old_obj = User.objects.get(pk=self.pk)
            if self.profile_image and self.profile_image != old_obj.profile_image:
                if old_obj.profile_image:
                    os.remove(old_obj.profile_image.path)
        super().save(*args, **kwargs)
