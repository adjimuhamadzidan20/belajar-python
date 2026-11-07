from django.shortcuts import render
from .forms import KontakForm
from .models import Kontak

# Create your views here.
def index(request):
    # modelKontak = Kontak.objects.all()
    formKontak = KontakForm(request.POST or None)
    error = None
    context = {
        'Judul': 'Kontak',
        'Heading': 'Kontak Kami',
        'Kontak': formKontak,
        'Error': error
        # 'Model': modelKontak
    }

    if request.method == 'POST':
        if formKontak.is_valid():
            # untuk print di console
            context['nama'] = formKontak.cleaned_data.get('nama')
            context['email'] = formKontak.cleaned_data.get('email')
            context['pesan'] = formKontak.cleaned_data.get('pesan')
            print(context['nama'])
            print(context['email'])
            print(context['pesan'])

            # masuk ke database
            Kontak.objects.create(
                nama = formKontak.cleaned_data.get('nama'),
                email = formKontak.cleaned_data.get('email'),
                pesan = formKontak.cleaned_data.get('pesan'),
            )
        else:
            error = formKontak.errors
        

    return render(request, 'kontak/index.html', context)