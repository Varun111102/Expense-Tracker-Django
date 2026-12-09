from django.db import models

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food & Dining'),
        ('Transport', 'Transport & Fuel'),
        ('Bills', 'Bills & Utilities'),
        ('Shopping', 'Shopping'),
        ('Entertainment', 'Entertainment'),
        ('Hospital','Hospital Medical Bills'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Other')
    date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - ₹{self.amount}"

     