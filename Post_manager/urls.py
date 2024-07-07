from django.urls import path
from Post_manager.views import ArticleCreationView, UserArticlesView, TagArticleView, SpecificArticleView, CreateTagView

urlpatterns = [
    path('article-create', ArticleCreationView.as_view(), name='article-create'),
    path('create-tag/', CreateTagView, name='category-create'),
    path('articles/user/<str:username>/<int:id>/', UserArticlesView.as_view(), name='user-article'),
    path('categories/article/<slug:slug>/', TagArticleView.as_view(), name= 'categories-article'),
    path('article/<slug:slug>/<int:id>', SpecificArticleView.as_view(), name='specific-article'),
]