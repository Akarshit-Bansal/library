from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator
from decimal import Decimal

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    quantity = models.PositiveIntegerField(default=1, validators=[MaxValueValidator(50)])
    available = models.BooleanField(default=True)
    cost = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.title} by {self.author}"

class IssuedBook(models.Model):
    book = models.ForeignKey('Book', on_delete=models.CASCADE)
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    issue_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)
    returned = models.BooleanField(default=False)
    late_fee = models.DecimalField(max_digits=6, decimal_places=2, default=Decimal('0.00'))
    misplaced_fee = models.DecimalField(max_digits=6, decimal_places=2, default=Decimal('0.00'))
    fees_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.book.title} issued to {self.member.username}"
