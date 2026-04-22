from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('author/<int:pk>/', views.author_detail, name='author_detail'),
    path('books/', views.books_list, name='books_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
]