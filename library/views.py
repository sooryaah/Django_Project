from django.shortcuts import render
from rest_framework import generics
from .models import Author, Book, Borrower
from .serializers import AuthorSerializer, BookSerializer, BorrowerSerializer


class AuthorListCreateView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.select_related('author').all()
    serializer_class = BookSerializer


class BorrowerListCreateView(generics.ListCreateAPIView):
    queryset = Borrower.objects.select_related('book', 'book__author').all()
    serializer_class = BorrowerSerializer


def index(request):
    return render(request, 'library/index.html')
