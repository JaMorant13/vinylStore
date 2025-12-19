from django.http import HttpResponse
from django.shortcuts import render
from .models import Item
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserCreationForm


def home(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def items(request):
    all_items = Item.objects.all()
    return render(request, "base.html", {"all_items": all_items})


def one_item(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def cart(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def user_profile(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def login(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def logout(request):
    return HttpResponse("<h1>Эта страница ещё не готова, она появится позже.</h1>")


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        else:
            form = CustomUserCreationForm()
            return render(request, 'accounts/register.html', {'form': form})