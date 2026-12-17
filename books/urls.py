from django.urls import path
from . import views

urlpatterns = [
    path('fbv/', views.book_list_fbv, name='book-list-fbv'),
    path('cbv/', views.BookListView.as_view(), name='book-list-cbv'),
    path('add/', views.add_book, name='add-book'),
    path('authors/', views.author_list, name='author-list'),
    path('authors/add/', views.author_create, name='author-create'), 
    path('update/<int:pk>/', views.update_book, name='update-book'),
    path('delete/<int:pk>/', views.delete_book, name='delete-book'), 
    path('register/', views.register, name='register'),
    path('catalogue/', views.user_book_list, name='user-book-list'),
    path('catalogue/<uuid:uid>/', views.user_book_detail, name='user-book-detail'),
    path('reading-list/', views.my_reading_list, name='my-reading-list'),
    path('add-to-reading-list/<uuid:uid>/', views.add_to_reading_list, name='add-to-reading-list'),
    path('remove-from-reading-list/<uuid:uid>/', views.remove_from_reading_list, name='remove-from-reading-list'),
    path('profile/', views.user_profile, name='user-profile'),
    path('<uuid:uid>/', views.book_detail, name='book-detail'),   
]