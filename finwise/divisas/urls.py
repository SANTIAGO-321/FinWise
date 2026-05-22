from django.urls import path
from . import views

urlpatterns = [
    path('', views.convertidor_view, name='divisas'),
]
