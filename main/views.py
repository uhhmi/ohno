from django.shortcuts import redirect
from django.db.models.base import Model as Model
from django.contrib.auth.views import  LoginView
from django.views.generic.list import ListView
from django.views.generic.edit import CreateView, UpdateView
from .models import User
from Post_manager.models import Article, Categories
from .forms import RegisterForm, UpdateForm
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin


class HomeView(ListView):

    template_name = 'mainON.html'

    def get_queryset(self):
   
        articles = Article.objects.filter(published=True)
        return articles

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        users_list = User.objects.all()[:5]
        if users_list:
            context['users_list'] = users_list

        categories_list = Categories.objects.all()[:10]
        if categories_list:
            context['categories_list'] = categories_list
       
        context['title'] = 'OH NO !'

        page_number = self.request.GET.get('page')
        if page_number:
            article_list = context['object_list']  
            paginator = Paginator(article_list, 9)
            page_obj = paginator.get_page(page_number)
            context['page_obj'] = page_obj

        return context

    def dispatch(self, request, *args, **kwargs):
        """
        Optional authentication check (uncomment if necessary).
        """
        # if not request.user.is_authenticated:
        #     return HttpResponseRedirect('/login/')  # Redirect to login page
        return super().dispatch(request, *args, **kwargs)
    
class RegisterManagerView(CreateView):

    model = User
    form_class = RegisterForm
    template_name = 'registerON.html'
    success_url = reverse_lazy('home')
    success_message = 'Registered Successfully'
    
    def form_valid(self, form):
        return super().form_valid(form)
    
    def get_success_url(self) -> str:
        if self.request.user.is_authenticated:
            return '/home/'
        return super().get_success_url()

class LoginManagerView(LoginView):
    
    template_name = 'LoginON.html'
    success_url = '/home/'

    def get_success_url(self) -> str:
        if self.request.user.is_authenticated:
            return '/home/'
        return super().get_success_url()
    

def logout_view(request):
    logout(request)
    return redirect('login')

class ExtendUserView(LoginRequiredMixin, UpdateView):

    model = User
    form_class = UpdateForm
    template_name = 'UserInfo.html'
    success_url =('/home/')
    success_message = 'Successfully Edited'

    def dispatch(self,request, *args, **kwargs):
        if request.user.is_authenticated:
            user = User.objects.get(slug=self.kwargs['slug'])

            if user != request.user:
                return redirect('logout')
        return super().dispatch(request, *args, **kwargs)    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.all()[:10]
        context['title'] = f'OHNO! {self.request.user.username} data'
        return context
    

