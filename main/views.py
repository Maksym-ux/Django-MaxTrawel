
from .forms import CalculatorForm, OrderForm, RegisterForm
from .utils import calculate_price

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

def index(request):
    return render(request, "index.html")

# Калькулятор
def calculator(request):
    result = None
    if request.method == "POST":
        form = CalculatorForm(request.POST)
        if form.is_valid():
            weight = form.cleaned_data['weight']
            # Простий приклад розрахунку ціни
            result = weight * 10
    else:
        form = CalculatorForm()
    return render(request, "calculator.html", {"form": form, "result": result})

# Сторінка замовлення (тільки для авторизованих)
@login_required
def order_form(request):
    price = None
    success = False
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            weight = form.cleaned_data['weight']
            price = weight * 10  # простий розрахунок
            success = True
    else:
        form = OrderForm()
    return render(request, "order_form.html", {"form": form, "price": price, "success": success})

# Реєстрація користувача
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("index")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

# Логін користувача
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get("next") or "index"
            return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("index")