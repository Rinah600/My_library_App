
from django.db import models
from django.core.exceptions import ValidationError
import uuid
from django.contrib.auth.models import User


class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Book(models.Model):
    public_uid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    publication_date = models.DateField()
    description = models.TextField(blank=True)

    # Number of physical copies
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)

    # Uploaded PDF ebook
    pdf_file = models.FileField(upload_to='books/pdfs/', blank=True, null=True)
    #image uploads
    cover_image = models.ImageField(upload_to='books/covers/', blank=True, null=True)
    

    def clean(self):
        if self.available_copies > self.total_copies:
            raise ValidationError(
                "Available copies cannot exceed total copies."
            )

    @property
    def is_available(self):
        return self.available_copies > 0

    def __str__(self):
        return self.title

#enables users to add books to their reading list   
class ReadingList(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'book')

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"  