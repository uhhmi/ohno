from django.contrib import admin
from .models import User
# Register your models here.

class CustomUsersAdmin(admin.ModelAdmin):
    list_display = ['profile_image','username', 'email', 'is_staff']
    prepopulated_fields = {'slug': ('username',)}
    
admin.site.register(User, CustomUsersAdmin)
