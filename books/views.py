from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Book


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
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    context = {'book': book}
    return render(request, 'books/book_detail.html', context)
