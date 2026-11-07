from django.shortcuts import render
from .models import Artikel 

# halaman artikel blog
def index(request):
    articles = Artikel.objects.all()
    namaKategori = Artikel.objects.values('kategori__nama').distinct()
    context = {
        'Judul': 'Blog',
        'Heading': 'Artikel Blog',
        'Artikels': articles,
        'NamaKategori': namaKategori
    }
    return render(request, 'blog/index.html', context)

# halaman detail artikel
def detailArtikel(request, idInput):
    details = Artikel.objects.get(id = idInput)
    context = {
        'Judul': 'Detail Blog',
        'Heading': 'Detail Artikel',
        'Detail': details
    }
    return render(request, 'blog/detail.html', context)

# halaman kategori artikel
def kategoriArtikel(request, kategoriInput):
    kategori = Artikel.objects.filter(kategori__nama__iexact=kategoriInput)
    namaKategori = Artikel.objects.values('kategori__nama').distinct()
    context = {
        'Judul': 'Kategori Blog',
        'Heading': 'Kategori Artikel Blog',
        'Kategori': kategori,
        'NamaKategori': namaKategori
    }
    return render(request, 'blog/kategori.html', context)

