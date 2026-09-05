from django.contrib import admin
from .models import Article, Categories
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):

    prepopulated_fields = {'slug': ('category_name',)}

class ArticleAdmin(admin.ModelAdmin):

    list_display = ("poster_id", "title", "category")

admin.site.register(Article, ArticleAdmin)
admin.site.register(Categories, CategoryAdmin)
