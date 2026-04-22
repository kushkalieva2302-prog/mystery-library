from django.shortcuts import render, get_object_or_404
from .models import Author, Book


def home(request):
    authors = Author.objects.all()
    return render(request, 'library/home.html', {'authors': authors})


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = Book.objects.filter(author=author)
    return render(request, 'library/author_detail.html', {
        'author': author,
        'books': books,
    })


def books_list(request):
    books = Book.objects.all()
    return render(request, 'library/books.html', {
        'books': books,
    })


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    title = book.title.lower()
    theme = "default"

    if "дракула" in title:
        theme = "dracula"
    elif "логово белого червя" in title:
        theme = "worm"
    elif "ребекка" in title:
        theme = "rebecca"
    elif "моя кузина рэйчел" in title:
        theme = "rachel"
    elif "призрак оперы" in title:
        theme = "phantom"
    elif "тайна жёлтой комнаты" in title:
        theme = "yellow_room"
    elif "лунный камень" in title:
        theme = "moonstone"
    elif "женщина в белом" in title:
        theme = "white_woman"
    elif "убийство в восточном экспрессе" in title:
        theme = "orient"
    elif "смерть на ниле" in title:
        theme = "nile"
    elif "убийства по алфавиту" in title:
        theme = "abc"
    elif "собака баскервилей" in title:
        theme = "baskerville"
    elif "этюд в багровых тонах" in title:
        theme = "scarlet"
    elif "знак четырёх" in title:
        theme = "four"
    elif "убийство на улице морг" in title:
        theme = "morgue"
    elif "тайна мари роже" in title:
        theme = "marie"
    elif "похищенное письмо" in title:
        theme = "letter"
    elif "холодный дом" in title:
        theme = "bleak"
    elif "тайна эдвина друда" in title:
        theme = "drood"

    return render(request, 'library/book_detail.html', {
        'book': book,
        'theme': theme,
    })