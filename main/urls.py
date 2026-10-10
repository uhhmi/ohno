from django.urls import path

from main.views import HomeView, health

urlpatterns = [
    path("health/", health),
    path('', HomeView.as_view(), name='home'),
]

