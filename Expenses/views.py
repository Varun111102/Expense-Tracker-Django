from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import Expense

def home(request):
    if request.method == 'POST':
        Expense.objects.create(
            title=request.POST['title'],
            amount=request.POST['amount'],
            category=request.POST['category'],
            date=request.POST['date'],
            notes=request.POST.get('notes', '')
        )
        return redirect('home')

    expenses = Expense.objects.all().order_by('-date')
    total = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    return render(request, 'home.html', {'expenses': expenses, 'total': total})

def delete_expense(request, id):
    expense = get_object_or_404(Expense, id=id)
    expense.delete()
    return redirect('home')
