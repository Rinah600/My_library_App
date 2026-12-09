from django.urls import path
from . import views

urlpatterns = [
 path('fbv/', views.book_list_fbv, name='book-list-fbv'),
 path('cbv/', views.BookListView.as_view(), name='book-list-cbv'),
 path('<int:pk>/', views.book_detail, name='book-detail'),
]