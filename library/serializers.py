from rest_framework import serializers
from .models import Author, Book, Borrower


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'email']


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.name', read_only=True)
    author_email = serializers.CharField(source='author.email', read_only=True)
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'author_name', 'author_email', 'published_date', 'available_copies']


class BorrowerSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    book_author = serializers.CharField(source='book.author.name', read_only=True)
    
    class Meta:
        model = Borrower
        fields = ['id', 'name', 'email', 'book', 'book_title', 'book_author', 'borrowed_date', 'return_date']

    def validate(self, data):
        book = data.get('book')
        if book and book.available_copies <= 0:
            raise serializers.ValidationError("This book is not available for borrowing.")
        return data

    def create(self, validated_data):
        book = validated_data['book']
        book.available_copies -= 1
        book.save()
        return super().create(validated_data)
