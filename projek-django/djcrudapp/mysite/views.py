from django.shortcuts import render

def index(request):
    context = {
        'judul': 'Beranda', 
        'heading': 'Selamat di website pulang pergi..'
    }

    return render(request, 'index.html', context) 