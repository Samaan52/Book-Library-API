from rest_framework import serializers
from .models import Library, BookShelf, Author, Book

class LibrarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Library
        fields = '__all__'

    def validate_name(self, value):
        if self.instance:
            if Library.objects.exclude(pk=self.instance.pk).filter(name__iexact=value).exists():
                raise serializers.ValidationError("Library with the same name already exists!")
        else:
            if Library.objects.filter(name__iexact=value).exists():
                raise serializers.ValidationError("Library with the same name already exists!")
        return value
class BookShelfSerializer(serializers.ModelSerializer):
    library_name = serializers.CharField(source='library.name', read_only=True)

    class Meta:
        model = BookShelf
        fields = '__all__'

    def validate(self, data):
        if not Library.objects.exists():
            raise serializers.ValidationError("Cannot create shelf. No library exists.")

        library = data.get('library')
        if library and not Library.objects.filter(pk=library.pk).exists():
            raise serializers.ValidationError("Invalid library!")

        name = data.get('name')
        if name and library:
            query = BookShelf.objects.filter(name__iexact=name, library=library)
            if self.instance:
                query = query.exclude(pk=self.instance.pk)
            if query.exists():
                raise serializers.ValidationError("Shelf with this name already exists in this library")

        return data

class AuthorSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()

    class Meta:
        model = Author
        fields = '__all__'

    def validate_email(self, value):
        if value:
            query = Author.objects.filter(email__iexact=value)
            if self.instance:
                query = query.exclude(pk=self.instance.pk)
            if query.exists():
                raise serializers.ValidationError("Author with this same email already exists!")
        return value

class BookSerializer(serializers.ModelSerializer):
    authors_detail = AuthorSerializer(source='authors', many=True, read_only=True)
    shelf_detail = BookShelfSerializer(source='shelf', read_only=True)
    author_names = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = '__all__'

    def get_author_names(self, obj):
        return [author.full_name for author in obj.authors.all()]

    def validate(self, data):
        shelf = data.get('shelf')
        if shelf and not BookShelf.objects.filter(pk=shelf.pk).exists():
            raise serializers.ValidationError("Invalid shelf specified")

        title = data.get('title')
        publisher = data.get('publisher')
        authors = data.get('authors', [])

        if title and publisher:
            query = Book.objects.filter(title__iexact=title, publisher__iexact=publisher)
            if self.instance:
                query = query.exclude(pk=self.instance.pk)

            for book in query:
                if set(book.authors.all()) == set(authors):
                    raise serializers.ValidationError("Book with the same title, authors and publisher already exists")

        return data




