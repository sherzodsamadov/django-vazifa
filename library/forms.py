# library/forms.py
from datetime import datetime
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['category', 'nomi', 'author', 'published_year', 'image', 'file']
        labels = {
            'category': 'Kategoriya',
            'nomi': 'Kitob nomi',
            'author': 'Muallif',
            'published_year': 'Chop etilgan yil',
            'image': 'Kitob muqovasi',
            'file': 'Kitob fayli',
        }

    def clean_published_year(self):
        year = self.cleaned_data.get('published_year')
        current_year = datetime.now().year
        if year is not None and (year < 1000 or year > current_year):
            raise forms.ValidationError(
                f"Yil 1000 dan {current_year} gacha bo‘lishi kerak."
            )
        return year


class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        label="Foydalanuvchi nomi (Username)",
        max_length=150,
        help_text="Majburiy. 150 ta belgidan oshmasligi kerak. Faqat harflar, raqamlar va @/./+/-/_ belgilari ruxsat etiladi.",
        error_messages={
            'unique': "Bu foydalanuvchi nomi allaqachon band.",
            'required': "Foydalanuvchi nomini kiritish majburiy.",
        },
    )
    password1 = forms.CharField(
        label="Parol",
        strip=False,
        widget=forms.PasswordInput,
        help_text=(
            "• Parol shaxsiy ma'lumotlaringizga juda o'xshash bo'lmasligi kerak.<br>"
            "• Parol kamida 8 ta belgidan iborat bo'lishi shart.<br>"
            "• Parol juda oddiy va keng tarqalgan bo'lmasligi kerak.<br>"
            "• Parol faqat raqamlardan iborat bo'lmasligi kerak."
        ),
    )
    password2 = forms.CharField(
        label="Parolni tasdiqlash",
        strip=False,
        widget=forms.PasswordInput,
        help_text="Tekshirish uchun yuqoridagi parolni qayta kiriting.",
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)