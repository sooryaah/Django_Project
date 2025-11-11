from django.contrib import admin
from .models import Author, Book, Borrower


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'available_copies']
    list_filter = ['author', 'published_date']
    search_fields = ['title', 'author__name']


@admin.register(Borrower)
class BorrowerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'book', 'borrowed_date', 'return_date']
    list_filter = ['borrowed_date', 'return_date']
    search_fields = ['name', 'email', 'book__title']
