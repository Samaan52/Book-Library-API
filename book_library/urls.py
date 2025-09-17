from django.urls import path
from .views import LibraryAPIView, BookShelfAPIView, AuthorAPIView, BookAPIView

urlpatterns = [

    path('libraries/', LibraryAPIView.as_view(), name='library-list-create'),
    path('libraries/<int:pk>/', LibraryAPIView.as_view(), name='library-detail'),

    path('shelves/', BookShelfAPIView.as_view(), name='shelf-list-create'),
    path('shelves/<int:pk>/', BookShelfAPIView.as_view(), name='shelf-detail'),

    path('authors/', AuthorAPIView.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', AuthorAPIView.as_view(), name='author-detail'),

    path('books/', BookAPIView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookAPIView.as_view(), name='book-detail'),


]