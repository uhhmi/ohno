from typing import Any

from django.conf import settings
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models.query import QuerySet
from django.shortcuts import get_object_or_404, redirect
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView

from .forms import ArticleCreationForm, CommentForm
from .models import Article, Categories, Comment
from .utils import (
    generate_post_id,
    get_or_create_cookie_token,
)


class ArticleCreationView(SuccessMessageMixin, CreateView):
    
    model = Article
    form_class = ArticleCreationForm
    template_name = 'article_create.html'
    success_url = '/'
    redirect_field_name = 'next'
    success_message = 'Created Successfully'
    
    def form_valid(self, form):
        cookie_token, new_cookie = get_or_create_cookie_token(
            self.request
        )

        form.instance.post_id = generate_post_id(
            cookie_token,
            "A",
        )

        response = super().form_valid(form)

        if new_cookie:
            response.set_cookie(
                "token",
                cookie_token,
                max_age=60 * 60 * 24 * 365 * 2,
                httponly=True,
                secure=not settings.DEBUG,
                samesite="Lax",
            )

        return response

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        kwargs["category_slug"] = self.request.GET.get("category")

        return kwargs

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
        return Article.objects.filter(category=category).order_by("-article_date", "-pk")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['slug'] = Categories.objects.get(slug=self.kwargs.get('slug'))
        return context

class SpecificArticleView(DetailView):
    model = Article
    template_name = "article_page.html"
    context_object_name = "article"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["categories_list"] = Categories.objects.order_by("?")[:10]
        context["comments"] = Comment.objects.filter(article=self.object)
        context["comment_form"] = CommentForm()

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        form = CommentForm(request.POST, request.FILES)

        if form.is_valid():
            comment = form.save(commit=False)

            # Article comes from the URL / DetailView
            comment.article = self.object

            cookie_token, new_cookie = get_or_create_cookie_token(request)

            comment.post_id = generate_post_id(
                cookie_token,
                "C",
            )

            comment.save()

            response = redirect(
                "specific-article",
                slug=self.object.slug
            )

            if new_cookie:
                response.set_cookie(
                    "token",
                    cookie_token,
                    max_age=60 * 60 * 24 * 365 * 2,
                    httponly=True,
                    secure=not settings.DEBUG,
                    samesite="Lax",
                )

            return response

        context = self.get_context_data()
        context["comment_form"] = form

        return self.render_to_response(context)