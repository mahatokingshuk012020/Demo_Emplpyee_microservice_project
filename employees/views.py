from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def home(request):
    return render(request, 'employees/home.html')


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Registration Successful")
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(
        request,
        'employees/register.html',
        {'form': form}
    )


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful")
            return redirect('home')
        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'employees/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, "Logged Out Successfully")
    return redirect('login')