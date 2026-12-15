from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Book
from .forms import BookForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Author
from .forms import AuthorForm
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm

# Function-based view
@login_required(login_url='/login/')
def book_list_fbv(request):
    books = Book.objects.all()
    context = {'books': books}
    return render(request, 'books/book_list.html', context)


# Class-based view
class BookListView(LoginRequiredMixin, ListView):
    model = Book
    context_object_name = 'books'
    login_url = '/login/'


# Detail view
@login_required(login_url='/login/')
def book_detail(request, uid):
    book = get_object_or_404(Book, public_uid=uid)
    context = {'book': book}
    return render(request, 'books/book_detail.html', context)




@login_required(login_url='/login/')
def add_book(request):

    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            new_book = form.save()
            print("Book successfully saved:", new_book)
            return redirect('book-list-fbv')

        else:
            print("Form errors:", form.errors)

    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})


# Update book
@login_required(login_url='/login/')
def update_book(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('book-detail', book.public_uid)

    else:
        form = BookForm(instance=book)

    return render(request, 'books/update_book.html', {'form': form, 'book': book})



# Delete book
@login_required(login_url='/login/')
def delete_book(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        book.delete()
        return redirect('book-list-fbv')

    return render(request, 'books/delete_book.html', {'book': book})


# Author List View
@login_required(login_url='/login/')
def author_list(request):
    authors = Author.objects.all()

    context = {
        'authors': authors
    }

    return render(request, 'books/author_list.html', context)


# Author Create View
@login_required(login_url='/login/')
def author_create(request):

    if request.method == 'POST':
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('author-list')

    else:
        form = AuthorForm()

    context = {
        'form': form
    }

    return render(request, 'books/author_form.html', context)

# Public User Book Catalogue
def user_book_list(request):
    search_query = request.GET.get('search', '')

    books = Book.objects.all()

    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__name__icontains=search_query)
        )

    context = {
        'books': books,
        'search_query': search_query
    }

    return render(request, 'books/user_book_list.html', context)

# Public User Book Detail
def user_book_detail(request, uid):
    book = get_object_or_404(Book, public_uid=uid)

    context = {
        'book': book
    }

    return render(request, 'books/user_book_detail.html', context)

# User Registration
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('user-login')

    else:
        form = UserCreationForm()

    context = {
        'form': form
    }

    return render(request, 'books/register.html', context)