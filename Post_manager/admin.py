from django.contrib import admin

from .models import Article, Categories, Comment

# Register your models here.

class CategoryAdmin(admin.ModelAdmin):

    prepopulated_fields = {'slug': ('category_name',)}

class ArticleAdmin(admin.ModelAdmin):

    list_display = ("poster_id", "title", "category")

class CommentAdmin(admin.ModelAdmin):

    list_display = ("poster_id",)

admin.site.register(Article, ArticleAdmin)
admin.site.register(Categories, CategoryAdmin)
admin.site.register(Comment, CommentAdmin)
