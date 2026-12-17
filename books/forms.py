
from datetime import date
from django import forms
from .models import Book, Author
from django.contrib.auth.models import User

class BookForm(forms.ModelForm):
    class Meta:
        model = Book

        fields = [
            "title",
            "author",
            "publication_date",
            "description",
            "total_copies",
            "available_copies",
            "pdf_file",
            "cover_image",
        ]

        labels = {
            "title": "Book Title",
            "publication_date": "Publication Date",
            "description": "Book Description",
            "total_copies": "Total Copies",
            "available_copies": "Available Copies",
            "pdf_file": "Upload Book (PDF)",
            "cover_image": "Upload Book Cover",
        }

        widgets = {
            "title": forms.TextInput(attrs={
                "placeholder": "Enter book title"
            }),

            "publication_date": forms.DateInput(attrs={
                "type": "date"
            }),

            "description": forms.Textarea(attrs={
                "placeholder": "Enter a description of the book",
                "rows": 5
            }),
        }

    def clean_title(self):
        title = (self.cleaned_data.get("title") or "").strip()

        if not title:
            raise forms.ValidationError(
                "Book title cannot be empty."
            )

        return title

    def clean_publication_date(self):
        pub_date = self.cleaned_data.get("publication_date")

        if pub_date and pub_date > date.today():
            raise forms.ValidationError(
                "Publication date cannot be in the future."
            )

        return pub_date

    def clean(self):
        cleaned_data = super().clean()

        total = cleaned_data.get("total_copies")
        available = cleaned_data.get("available_copies")

        if total is not None and available is not None:
            if available > total:
                raise forms.ValidationError(
                    "Available copies cannot exceed total copies."
                )

        return cleaned_data


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name']

        labels = {
            'name': 'Author Name',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter author name'
            }),
        }

class ProfileForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'username',
            'first_name',
            'last_name',
            'email'
        ]

        labels = {
            'username': 'Username',
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address'
        }