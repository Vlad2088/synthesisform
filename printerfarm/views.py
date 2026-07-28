from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from accounts.models import Customer
from .models import Printer, PrintJob, Material


@login_required
def index(request):
    """Главная: заказчиков — в кабинет, сотрудников — в дашборд оператора."""
    if Customer.objects.filter(user=request.user).exists():
        return redirect('profile')
    # Перенаправляем всех остальных авторизованных (операторы, админы) в дашборд
    return redirect('operators:operator_dashboard')
