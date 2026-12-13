from django.urls import path
from . import views

urlpatterns = [
 path('fbv/', views.book_list_fbv, name='book-list-fbv'),
 path('cbv/', views.BookListView.as_view(), name='book-list-cbv'),
 path('add/', views.add_book, name='add-book'),
 path('<int:pk>/', views.book_detail, name='book-detail'),
 path('update/<int:pk>/', views.update_book, name='update-book'),
path('delete/<int:pk>/', views.delete_book, name='delete-book'),
]