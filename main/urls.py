from django.urls import path
from main.views import HomeView, RegisterManagerView, LoginManagerView, ExtendUserView, logout_view

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('registration/', RegisterManagerView.as_view(), name='register'),
    path('login/', LoginManagerView.as_view(), name='login'),
    path('data/<slug:slug>/', ExtendUserView.as_view(), name='user-data'),
    path('logout/', logout_view, name='logout'),
]

