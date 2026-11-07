from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    context = {
        'title': 'Web Development',
        'developer': 'AdjiMZ'
    }
    return render(request, 'index.html', context)

def contact(request):
    return render(request, 'contact.html')