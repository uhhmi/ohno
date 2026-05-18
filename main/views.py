from django.urls import reverse_lazy
from Post_manager.models import Article, Categories
from django.shortcuts import redirect
from django.contrib.auth.views import  LoginView
from django.views.generic.list import ListView
from django.views.generic.edit import CreateView, UpdateView
from .models import User
from .forms import RegisterForm, UpdateForm
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin

class HomeView(ListView):

    model = Article
    template_name = 'mainON.html'
    context_object_name = 'articles'
    paginate_by = 9

    def get_queryset(self):

        articles = Article.objects.filter(published=True)
        return articles

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        users_list = User.objects.all()[:10]
        if users_list:
            context['users_list'] = users_list

        categories_list = Categories.objects.order_by('?')[:10]
        if categories_list:
            context['categories_list'] = categories_list

        context['title'] = 'OHNO!'

        return context

    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

class RegisterManagerView(SuccessMessageMixin, CreateView):

    model = User
    form_class = RegisterForm
    template_name = 'registerON.html'
    success_url = reverse_lazy('home')
    success_message = 'Registrado exitosamente'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home")
        return super().dispatch(request, *args, **kwargs)

class LoginManagerView(LoginView):
    template_name = 'LoginON.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home")
        return super().dispatch(request, *args, **kwargs)

def logout_view(request):
    logout(request)
    return redirect('login')

class ExtendUserView(SuccessMessageMixin,LoginRequiredMixin, UpdateView):

    model = User
    form_class = UpdateForm
    template_name = 'UserInfo.html'
    success_url = reverse_lazy("home")
    success_message = 'Actualizado exitosamente'

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories_list'] = Categories.objects.order_by('?')[:10]
        context['title'] = f'OHNO! {self.request.user.username} data'
        return context
