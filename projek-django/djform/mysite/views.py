from django.shortcuts import render
from .forms import formFields

def index(request):
    context = {
        'Judul': 'Django Form', 
        'Heading': 'Django Form'
    }

    if request.method == 'POST':
        context['email'] = request.POST['email']
        context['nama'] = request.POST['nama']
        print(context['email'])
        print(context['nama'])

    return render(request, 'index.html', context)

def form(request):
    form = formFields()
    return render(request, 'form.html', {
        'formInput': form
    })