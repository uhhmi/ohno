from typing import Any
from django.db.models.query import QuerySet
from django.http.response import HttpResponse as HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.edit import CreateView 
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import Article, Categories
from main.models import User
from django.contrib.auth.decorators import login_required
from .forms import ArticleCreationForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.text import slugify
from django.contrib.messages.views import SuccessMessageMixin

class ArticleCreationView(SuccessMessageMixin,LoginRequiredMixin, CreateView):
    
    model = Article
    form_class = ArticleCreationForm
    template_name = 'article_create.html'
    success_url = '/home/'
    login_url = '/login/'
    redirect_field_name = 'next'
    success_message = 'Created Successfully'

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.slug = slugify(form.instance.title)
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['title'] = 'Article Creation'
        return context
    
@login_required(login_url='login')
def CreateTagView(request): 
    
    categories_list = Categories.objects.order_by('?')[:10]
    if request.method == 'POST':

        category = request.POST.get('category')
        if category:
            category_sample = Categories(category_name=category)
            category_sample.save()
            messages.success(request, 'Category Tag Created')

            return redirect('home') 

    return render(request, 'tag_creation.html', {
        'title': 'Tags Creation',
        'categories_list': categories_list
    })

class UserArticlesView(ListView):
    
    model = Article
    template_name = 'users_articles.html'
    paginate_by = 9
    context_object_name = 'articles'

    def get_queryset(self) -> QuerySet[Any]:
        slug = self.kwargs.get('slug')
        user = get_object_or_404(User, slug=slug)
        return Article.objects.filter(author=user)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = get_object_or_404(User, slug=self.kwargs.get('slug'))
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        return context
    
class TagArticleView(ListView):

    model = Article
    template_name = 'category_articles.html'
    paginate_by = 9
    context_object_name = 'articles'
    
    def get_queryset(self) -> QuerySet[Any]:
        category_slug = self.kwargs.get('slug')
        category = get_object_or_404(Categories, slug=category_slug)
        return Article.objects.filter(categories=category)
    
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