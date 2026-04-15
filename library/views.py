from django.shortcuts import render
from .models import Book, Author


def home(request):
    authors = Author.objects.all()
    return render(request, 'library/home.html', {'authors': authors})


def books_list(request):
    author_id = request.GET.get('author')
    books = Book.objects.all()
    authors = Author.objects.all()

    if author_id:
        books = books.filter(author_id=author_id)

    return render(request, 'library/books.html', {
        'books': books,
        'authors': authors,
    })