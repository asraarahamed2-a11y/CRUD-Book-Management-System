from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price']

class PriceForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['price']