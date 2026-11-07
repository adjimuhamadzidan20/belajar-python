from django.shortcuts import render

# halaman index
def index(request):
    context = {
        'Judul': 'Beranda', 
        'Heading': 'Selamat Datang di Website Kami!'
    }
    return render(request, 'index.html', context)

def tentang(request):
    context = {
        'Judul': 'Tentang',
        'Heading': 'Tentang Kami'
    }
    return render(request, 'tentang.html', context)