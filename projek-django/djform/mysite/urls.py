from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('form/', views.form),
    path('admin/', admin.site.urls),
]
