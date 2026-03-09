from rest_framework import serializers
from .models import Book, Author


class AuthorSerializer(serializers.ModelSerializer):
    book_count = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ('id', 'first_name', 'last_name', 'age', 'book_count')

    def get_book_count(self, obj):
        return obj.books.count()

    def validate(self, attrs):
        if self.instance:
            if 'age' in attrs:
                attrs.pop('age')
        return attrs


class BookSerializer(serializers.ModelSerializer):
    GENRE_CHOICES = [
        ('Romance', 'Romance'),
        ('Sci-Fi', 'Sci-Fi'),
        ('History', 'History'),
        ('Mystery', 'Mystery'),
        ('Fantasy', 'Fantasy'),
    ]

    genre = serializers.ChoiceField(choices=GENRE_CHOICES)

    author = AuthorSerializer(read_only=True)

    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True
    )

    class Meta:
        model = Book
        fields = ('id', 'title', 'author', 'author_id', 'genre', 'page_count', 'publisher')


    def validate(self, data):
        if not self.instance:
            publisher_name = data.get('publisher')
            if publisher_name:
                books_by_publisher = Book.objects.filter(publisher=publisher_name)
                if books_by_publisher.count() >= 5:
                    raise serializers.ValidationError("This publisher has reached the maximum limit of 5 books.")
        return data

class BookUpdateSerializer(serializers.ModelSerializer):
    GENRE_CHOICES = [
        ('Romance', 'Romance'),
        ('Sci-Fi', 'Sci-Fi'),
        ('History', 'History'),
        ('Mystery', 'Mystery'),
        ('Fantasy', 'Fantasy'),
    ]
    genre = serializers.ChoiceField(choices=GENRE_CHOICES)

    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True
    )

    class Meta:
        model = Book
        fields = ('id', 'title', 'author_id', 'genre', 'page_count', 'publisher')
        read_only_fields = ('title',)

    def validate(self, data):
        instance = self.instance
        publisher_name = data.get('publisher', instance.publisher)

        books_by_publisher = Book.objects.filter(publisher=publisher_name).exclude(id=instance.id)

        if books_by_publisher.count() >= 5:
            raise serializers.ValidationError("This publisher has reached the maximum limit of 5 books.")

        return data