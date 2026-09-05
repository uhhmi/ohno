import secrets
from typing import Any
from django.conf import settings
from django.db.models.query import QuerySet
from django.shortcuts import get_object_or_404
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import Article, Categories
from .forms import ArticleCreationForm
from django.utils.text import slugify
from django.contrib.messages.views import SuccessMessageMixin

class ArticleCreationView(SuccessMessageMixin, CreateView):
    
    model = Article
    form_class = ArticleCreationForm
    template_name = 'article_create.html'
    success_url = '/'
    redirect_field_name = 'next'
    success_message = 'Created Successfully'
    
    def form_valid(self, form):
        cookie_token = self.request.COOKIES.get("token")
        new_cookie = False

        if cookie_token is None:
            cookie_token = secrets.token_hex(32)
            new_cookie = True

        form.instance._anon_token = cookie_token

        response = super().form_valid(form)

        if new_cookie:
            response.set_cookie(
                "token",
                cookie_token,
                max_age=60 * 60 * 24 * 365 * 2,  # 2 years
                httponly=True,
                secure=not settings.DEBUG,
                samesite="Lax",
            )

        return response

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['title'] = 'Article Creation'
        return context

class TagArticleView(ListView):

    model = Article
    template_name = 'category_articles.html'
    paginate_by = 9
    context_object_name = 'articles'

    def get_queryset(self) -> QuerySet[Any]:
        category_slug = self.kwargs.get('slug')
        category = get_object_or_404(Categories, slug=category_slug)
        return Article.objects.filter(category=category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['slug'] = Categories.objects.get(slug=self.kwargs.get('slug'))
        return context

class SpecificArticleView(DetailView):

    model = Article
    template_name = 'articles_page.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['article'] = Article.objects.get(slug=self.kwargs.get('slug'))
        return context
