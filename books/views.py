from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Book
from .forms import BookForm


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
            return redirect('book-detail', pk=book.pk)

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
