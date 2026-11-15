from django.shortcuts import render, redirect, get_object_or_404
from . models import Tujuan 
from . forms import TujuanForm
from django.contrib import messages

def index(request):
    dataTujuan = Tujuan.objects.all()
    context = {
        'judul': 'Daftar Tujuan', 
        'heading': 'Berikut data daftar tujuan',
        'tujuan': dataTujuan
    }

    return render(request, 'pulangpergi/index.html', context) 

# fungsi tambah
def addTujuan(request):
    formTujuan = TujuanForm(request.POST or None, request.FILES or None)
    error = None 
    context = {
        'judul': 'Tambah Tujuan', 
        'heading': 'Tambah tujuan baru',
        'form': formTujuan,
        'error': error
    }
    
    if request.method == 'POST':
        if formTujuan.is_valid():
            # untuk print di console
            context['pengemudi'] = formTujuan.cleaned_data.get('namaPengemudi')
            context['penumpang'] = formTujuan.cleaned_data.get('namaPenumpang')
            context['tujuan'] = formTujuan.cleaned_data.get('tujuan')
            print(context['pengemudi'])
            print(context['penumpang'])
            print(context['tujuan'])

            # masuk ke database
            formTujuan.save()
            messages.success(request, 'Data Berhasil tersimpan')
            return redirect('pulangpergi:index')
        else:
            error = formTujuan.errors
    
    return render(request, 'pulangpergi/create.html', context) 

# fungsi hapus
def deleteTujuan(request, slug):
    Tujuan.objects.filter(slug=slug).delete()
    messages.info(request, 'Data Berhasil terhapus')
    return redirect('pulangpergi:index')

# fungsi update
def updateTujuan(request, slug):
    dataTujuan = get_object_or_404(Tujuan, slug=slug)
    formTujuan = TujuanForm(request.POST or None, request.FILES or None, instance=dataTujuan)
    error = None 
    context = {
        'judul': 'Rubah Tujuan', 
        'heading': 'Merubah data tujuan',
        'form': formTujuan,
        'error': error
    }
    
    if request.method == 'POST':
        if formTujuan.is_valid():
            # untuk print di console
            context['pengemudi'] = formTujuan.cleaned_data.get('namaPengemudi')
            context['penumpang'] = formTujuan.cleaned_data.get('namaPenumpang')
            context['tujuan'] = formTujuan.cleaned_data.get('tujuan')
            print(context['pengemudi'])
            print(context['penumpang'])
            print(context['tujuan'])

            # masuk ke database
            formTujuan.save()
            messages.success(request, 'Data Berhasil terubah')
            return redirect('pulangpergi:index')
        else:
            error = formTujuan.errors
    
    return render(request, 'pulangpergi/update.html', context) 
