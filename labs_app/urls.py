from django.urls import path
from labs_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('1', views.lab1, name = 'lab1'),
]