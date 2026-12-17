# library/test_views.py
import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse


@pytest.mark.django_db
def test_book_list_view_status_200(client):
    User = get_user_model()
    user = User.objects.create_user(username="sherzod", password="testpassword123")
    client.force_login(user)

    url = reverse("book_list")
    response = client.get(url)

    assert response.status_code == 200