
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book


# Display all books
def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})

# Add a new book
def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        price = request.POST.get('price')

        Book.objects.create(
            title=title,
            price=price
        )

        return redirect('book_list')

    return render(request, 'books/add_book.html')


# Update an existing book
def update_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.save()
        return redirect('book_list')

    return render(request, 'books/update_book.html', {'book': book})


# Delete a book
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('book_list')
