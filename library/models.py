from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='authors/', blank=True, null=True)
    photo2 = models.ImageField(upload_to='authors/', blank=True, null=True)
    photo3 = models.ImageField(upload_to='authors/', blank=True, null=True)

    country = models.CharField(max_length=100, blank=True)
    birth_year = models.IntegerField(blank=True, null=True)
    birth_place = models.CharField(max_length=150, blank=True)

    autobiography = models.TextField(blank=True)
    famous_for = models.TextField(blank=True)
    writing_path = models.TextField(blank=True)

    books_count = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    cover = models.ImageField(upload_to='books/', blank=True, null=True)

    image1 = models.ImageField(upload_to='book_details/', blank=True, null=True)
    image2 = models.ImageField(upload_to='book_details/', blank=True, null=True)
    image3 = models.ImageField(upload_to='book_details/', blank=True, null=True)
    image4 = models.ImageField(upload_to='book_details/', blank=True, null=True)

    description = models.TextField(blank=True)
    plot = models.TextField(blank=True)
    history = models.TextField(blank=True)

    year = models.IntegerField(blank=True, null=True)
    pages = models.IntegerField(blank=True, null=True)
    language = models.CharField(max_length=50, blank=True)

    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title