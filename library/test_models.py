# library/test_models.py
import pytest
from library.models import Book


@pytest.mark.django_db
def test_book_creation():
    book = Book.objects.create(
        nomi="Alpomish",
        author="Fozil Yo'ldosh o'g'li",
        published_year=1998,
    )
    assert book.nomi == "Alpomish"
    assert book.author == "Fozil Yo'ldosh o'g'li"