from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from . forms import RegisterUserForm

def index(request):
    context = {
        'judul': 'Beranda', 
        'heading': 'Halaman Beranda'
    }

    return render(request, 'index.html', context)

# fungsi register
def register_user(request):
    if request.method == 'POST':
        registerUser = RegisterUserForm(request.POST or None)
        if registerUser.is_valid():
            messages.success(request, 'Register berhasil')
            registerUser.save()
            return redirect('index')
        else:
            messages.error(request, 'Register gagal')
            return redirect('register')
    else:
        registerUser = RegisterUserForm()

    context = {
        'judul': 'Register', 
        'heading': 'Halaman Register',
        'form': registerUser
    }

    return render(request, 'register.html', context)

# fungsi login
def login_user(request):
    context = {
        'judul': 'Login', 
        'heading': 'Halaman Login'
    }

    if request.method == 'POST':
        username_input = request.POST['username']
        password_input = request.POST['password']

        user = authenticate(request, username=username_input, password=password_input)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login berhasil')
            return redirect('index')
        else:
            messages.error(request, 'Login gagal')
            return redirect('login')

    return render(request, 'login.html', context)

# fungsi logout
def logout_user(request):
    context = {
        'judul': 'Logout', 
        'heading': 'Yakin ingin logout?'
    }

    if request.method == 'POST':
        logout_sistem = request.POST['keluar']
        if logout_sistem == 'keluar':
            logout(request)
            messages.success(request, 'Logout berhasil')
            return redirect('index')

    return render(request, 'logout.html', context)
    