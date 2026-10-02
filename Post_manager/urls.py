from django.urls import path

from Post_manager.views import ArticleCreationView, SpecificArticleView, TagArticleView

urlpatterns = [
    path('article-create', ArticleCreationView.as_view(), name='article-create'),
    path('categories/article/<slug:slug>/', TagArticleView.as_view(), name= 'categories-article'),
    path('article/<slug:slug>/', SpecificArticleView.as_view(), name='specific-article'),
]