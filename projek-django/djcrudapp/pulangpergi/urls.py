from django.urls import path
from . import views

app_name = 'pulangpergi'
urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.addTujuan, name="create"),
    path('delete/<slug:slug>/', views.deleteTujuan, name="delete"),
    path('update/<slug:slug>/', views.updateTujuan, name="update"),
]
