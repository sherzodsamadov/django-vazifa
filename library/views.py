# library/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .models import Book, Category
from .forms import BookForm, CustomUserCreationForm
from .serializers import BookSerializer


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def book_list_view(request):
    books = Book.objects.select_related('category').all()
    return render(request, 'library/book_list.html', {'books': books})


def book_detail_view(request, id):
    book = get_object_or_404(Book.objects.select_related('category'), id=id)
    return render(request, 'library/book_detail.html', {'book': book})


class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        return Book.objects.select_related('category').all()


@login_required
def book_create_view(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'library/book_form.html', {'form': form})


@login_required
def book_edit_view(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('custom_admin')
    else:
        form = BookForm(instance=book)

    return render(request, 'library/book_form.html', {'form': form, 'book': book})


@login_required
def custom_admin_view(request):
    books = Book.objects.select_related('category').order_by('-id')
    categories = Category.objects.all()
    form = BookForm()

    if request.method == 'POST':
        if 'add_category' in request.POST:
            cat_name = request.POST.get('category_name', '').strip()
            if cat_name:
                Category.objects.get_or_create(name=cat_name)
            return redirect('custom_admin')

        elif 'assign_category' in request.POST:
            book_id = request.POST.get('book_id')
            cat_id = request.POST.get('category_id')
            book = get_object_or_404(Book, id=book_id)
            book.category_id = int(cat_id) if cat_id else None
            book.save()
            return redirect('custom_admin')

        else:
            form = BookForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                return redirect('custom_admin')

    return render(request, 'library/custom_admin.html', {
        'books': books,
        'categories': categories,
        'form': form,
    })


@login_required
def book_delete_view(request, id):
    if request.method == 'POST':
        book = get_object_or_404(Book, id=id)
        book.delete()
    return redirect('custom_admin')


# DRF ViewSet (12-topshiriq)
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.select_related('category').all()
    serializer_class = BookSerializer