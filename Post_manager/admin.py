from django.contrib import admin
from .models import Article, Categories
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):

    prepopulated_fields = {'slug': ('category_name',)}

admin.site.register(Article)
admin.site.register(Categories, CategoryAdmin)