from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm
from django.views.decorators.http import require_http_methods
from django.http import HttpResponse

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if request.htmx:
                response = HttpResponse()
                response['HX-Redirect'] = '/'
                return response
            return redirect('/')
    else:
        form = AuthenticationForm()
    
    context = {'form': form}
    if request.htmx:
        return render(request, 'core/partials/login_form.html', context)
    return render(request, 'core/login.html', context)

def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if request.htmx:
                response = HttpResponse()
                response['HX-Redirect'] = '/'
                return response
            return redirect('/')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    if request.htmx:
        return render(request, 'core/partials/register_form.html', context)
    return render(request, 'core/register.html', context)
