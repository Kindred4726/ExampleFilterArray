from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/filter/', views.filter_array, name='filter_array'),
]