from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('', views.index, name='index'),
    path('detail/<slug:idInput>/', views.detailArtikel),
    path('kategori/<str:kategoriInput>/', views.kategoriArtikel)
]