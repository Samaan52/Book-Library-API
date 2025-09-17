from django.db import models
from django.core.validators import RegexValidator

class Library(models.Model):
    name = models.CharField(max_length=100, unique=True)
    location = models.TextField()
    pincode = models.IntegerField(
        max_length=6,
        validators=[RegexValidator(r'^\d{6}$', 'Pincode must be 6 digits')]
    )
    contact_info = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class BookShelf(models.Model):
    name = models.CharField(max_length=100)
    library = models.ForeignKey(Library, on_delete=models.CASCADE, related_name='shelves')
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['name','library']

    def __str__(self):
        return f"{self.name} ({self.library.name})"

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField (unique = True, null= True, blank= True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True, blank=True, null=True)
    publisher = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    shelf = models.ForeignKey(BookShelf, on_delete=models.CASCADE, related_name="books")
    authors = models.ManyToManyField(Author, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['title', 'publisher']

    def __str__(self):
        return self.title




