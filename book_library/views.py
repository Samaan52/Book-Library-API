from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Library, BookShelf, Author, Book
from .serializers import LibrarySerializer, BookShelfSerializer, AuthorSerializer, BookSerializer
from .pagination import StandardResultsSetPagination

class LibraryAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            library = get_object_or_404(Library, pk=pk)
            serializer = LibrarySerializer(library)
            return Response(serializer.data)

        libraries = Library.objects.all()
        serializer = LibrarySerializer(libraries, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LibrarySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        library = get_object_or_404(Library, pk=pk)
        serializer = LibrarySerializer(Library, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        library = get_object_or_404(Library, pk=pk)
        library.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class BookShelfAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            shelf = get_object_or_404(BookShelf, pk=pk)
            serializer = BookShelfSerializer(shelf)
            return Response(serializer.data)

        shelves = BookShelf.objects.select_related('library').all()
        serializer = BookSerializer(shelves, many=True)
        return Response(serializer.data)

    def post(self, request, pk=None):
        serializer = BookShelfSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        shelf = get_object_or_404(BookShelf, pk=pk)
        serializer = BookShelfSerializer(shelf, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        shelf = get_object_or_404(BookShelf, pk=pk)
        shelf.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class AuthorAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            author = get_object_or_404(Author, pk=pk)
            serializer = AuthorSerializer(author)
            return Response(serializer.data)

        authors = Author.objects.all()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        author = get_object_or_404(Author, pk=pk)
        serializer = AuthorSerializer(author, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        author = get_object_or_404(Author, pk=pk)
        author.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class BookAPIView(APIView):
    pagination_class = StandardResultsSetPagination

    def get(self, request, pk=None):
        if pk:
            book = get_object_or_404(Book, pk=pk)
            serializer = BookSerializer(book)
            return Response(serializer.data)

        queryset = Book.objects.select_related('shelf').prefetch_related('authors').all()

        search = request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(authors__first_name__icontains=search) |
                Q(authors__last_name__icontains=search) |
                Q(shelf__name__icontains=search) |
                Q(shelf__name__icontains=search)
            ).distinct()

        author_filter = request.query_params.get('author', None)
        if author_filter:
            queryset = queryset.filter(
                Q(authors__first_name__icontains=author_filter) |
                Q(authors__last_name__icontains=author_filter)
            ).distinct()

        publisher_filter = request.query_params.get('publisher', None)
        if publisher_filter:
            queryset = queryset.filter(publisher__icontains=publisher_filter)

        ordering = request.query_params.get('ordering','title')
        valid_orderings = ['title', '-title', 'created_at', '-created_at', 'authors__last_name', '-authors__last_name' ]
        if ordering in valid_orderings:
            queryset = queryset.order_by(ordering)

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request)
        if page is not None:
            serializer = BookSerializer(page, many=True)
            return paginator.get_paginated_response(serializer.data)

        serializer = BookSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(selfself, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)





