from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Book, IssuedBook
from .forms import BookForm, UserRegistrationForm, UserLoginForm, IssueBookForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from django.shortcuts import redirect

def home(request):
    return redirect('list_books')

def list_books(request):
    books = Book.objects.all()
    # Calculate dynamic availability for each book based on quantity > 0
    for book in books:
        book.dynamic_available = book.quantity > 0
        # Count issued books not returned
        book.issued_count = book.issuedbook_set.filter(returned=False).count()
    # Get all issued books that are not returned
    issued_books_not_returned = IssuedBook.objects.filter(returned=False)
    return render(request, 'main/list_books.html', {'books': books, 'issued_books_not_returned': issued_books_not_returned})

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_books')
    else:
        form = BookForm()
    return render(request, 'main/add_book.html', {'form': form})

def edit_book(request, pk):
    book = Book.objects.get(pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list_books')
    else:
        form = BookForm(instance=book)
    return render(request, 'main/edit_book.html', {'form': form})

def delete_book(request, pk):
    book = Book.objects.get(pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('list_books')
    return render(request, 'main/delete_book.html', {'book': book})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'main/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('list_books')
            else:
                form.add_error(None, 'Invalid username or password')
        # Added missing indentation here
    else:
        form = UserLoginForm()
    return render(request, 'main/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def issue_book(request, book_id=None):
    from django.contrib import messages
    if request.method == 'POST':
        form = IssueBookForm(request.POST)
        if form.is_valid():
            issued_book = form.save(commit=False)
            book = issued_book.book
            # Check if issuing exceeds quantity
            issued_count = issued_book.book.issuedbook_set.filter(returned=False).count()
            if issued_count >= book.quantity:
                messages.error(request, f"Cannot issue book '{book.title}'. Maximum quantity ({book.quantity}) already issued.")
                return redirect('list_books')
            issued_book.returned = False
            issued_book.save()
            # Mark the book as unavailable if all copies issued
            if issued_count + 1 >= book.quantity:
                book.available = False
                book.save()
            messages.success(request, f"Book '{book.title}' issued successfully to {issued_book.member.username}.")
            return redirect('list_books')
    else:
        if book_id:
            from .models import Book
            try:
                book = Book.objects.get(pk=book_id)
                form = IssueBookForm(initial={'book': book})
            except Book.DoesNotExist:
                form = IssueBookForm()
        else:
            form = IssueBookForm()
        return render(request, 'main/issue_book.html', {'form': form})

from django.utils import timezone
from datetime import timedelta
from .forms import ReturnBookForm

def return_book(request, pk):
    issued_book = IssuedBook.objects.get(pk=pk)
    loan_period_days = 7  # Fixed loan period changed to 7 days
    due_date = issued_book.issue_date + timedelta(days=loan_period_days)
    late_fee_fixed = 150.00  # Fixed late fee Rs. 150
    misplaced_fee_fixed = issued_book.book.cost  # Misplaced fee set to book cost

    # Generate UPI payment QR code dynamically based on fees
    upi_id = "8077418972@ptaxis"

    if request.method == 'POST':
        confirm_return = request.POST.get('confirm_return')
        if confirm_return == 'no':
            # If user selects No, redirect back to list_books without returning
            return redirect('list_books')
        
        form = ReturnBookForm(request.POST, instance=issued_book)
        if form.is_valid():
            returned_book = form.save(commit=False)
            returned_book.returned = True

            # Use the return_date from the form
            return_date = form.cleaned_data.get('return_date')
            returned_book.return_date = return_date

            # Apply fixed late fee if return_date exceeds due_date
            if return_date > due_date:
                returned_book.late_fee = late_fee_fixed
            else:
                returned_book.late_fee = 0.00

            # Apply misplaced fee if is_misplaced is checked
            is_misplaced = form.cleaned_data.get('is_misplaced')
            if is_misplaced:
                returned_book.misplaced_fee = misplaced_fee_fixed
            else:
                returned_book.misplaced_fee = 0.00

            returned_book.save()

            # Mark the book as available
            book = returned_book.book
            book.available = True
            book.save()

            return redirect('list_books')
    else:
        # Pre-fill the form with zero fees and current date
        current_date = timezone.now().date()
        initial_data = {'late_fee': 0.00, 'misplaced_fee': 0.00, 'fees_paid': False, 'return_date': current_date, 'is_misplaced': False}
        if current_date > due_date:
            initial_data['late_fee'] = late_fee_fixed
        form = ReturnBookForm(instance=issued_book, initial=initial_data)

    # Calculate total fees for QR code
    total_fees = 0.0
    if form.instance.late_fee:
        total_fees += form.instance.late_fee
    if form.instance.misplaced_fee:
        total_fees += form.instance.misplaced_fee

    if total_fees > 0:
        upi_uri = f"upi://pay?pa={upi_id}&pn=Library+Fees&am={total_fees}&cu=INR"
        import qrcode
        import base64
        from io import BytesIO
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(upi_uri)
        qr.make(fit=True)
        img = qr.make_image(fill_color='black', back_color='white')
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        qr_code_base64 = base64.b64encode(buffered.getvalue()).decode()
    else:
        qr_code_base64 = None

    return render(request, 'main/return_book.html', {'issued_book': issued_book, 'form': form, 'qr_code_base64': qr_code_base64})
