from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Book, IssuedBook

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'quantity', 'available']

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class UserLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class IssueBookForm(forms.ModelForm):
    class Meta:
        model = IssuedBook
        fields = ['book', 'member']

class ReturnBookForm(forms.ModelForm):
    return_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), required=True)
    is_misplaced = forms.BooleanField(required=False, label="Is the book misplaced?")

    class Meta:
        model = IssuedBook
        fields = ['return_date', 'late_fee', 'misplaced_fee', 'fees_paid']
        widgets = {
            'late_fee': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'misplaced_fee': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'fees_paid': forms.CheckboxInput(),
        }
