# library/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from .views import (
    book_list_view,
    BookListView,
    book_detail_view,
    book_create_view,
    book_edit_view,
    custom_admin_view,
    book_delete_view,
    register_view,
    BookViewSet,
)

router = DefaultRouter()
router.register('library', BookViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', book_list_view, name='home'),
    path('books/', book_list_view, name='book_list'),
    path('books/add/', book_create_view, name='book_create'),
    path('books/<int:id>/', book_detail_view, name='book_detail'),
    path('books/<int:id>/edit/', book_edit_view, name='book_edit'),
    path('books-fbv/', book_list_view, name='book_list_fbv'),
    path('books-cbv/', BookListView.as_view(), name='book_list_cbv'),
    path('panel/', custom_admin_view, name='custom_admin'),
    path('panel/delete/<int:id>/', book_delete_view, name='book_delete'),

    # 8-hafta: Register, Login va Logout
    path('register/', register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    # 12-hafta: Django REST Framework API
    path('api/', include(router.urls)),
]