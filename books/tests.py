from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from users.models import User
from books.models import Book


class BookAPITest(TestCase):

    def setUp(self):

        self.client = APIClient()

        self.admin = User.objects.create_user(
            email="admin@test.com",
            password="12345678",
            is_staff=True
        )

        self.user = User.objects.create_user(
            email="user@test.com",
            password="12345678"
        )

        self.book = Book.objects.create(
            title="Python",
            author="Autor",
            country="Brasil",
            cover="HARD",
            stock=5,
            daily_fee=Decimal("2.00")
        )

    def test_public_book_list(self):

        response = self.client.get("/books/")

        self.assertEqual(response.status_code, 200)

    def test_admin_can_create_book(self):

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.post(
            "/books/",
            {
                "title": "Django",
                "author": "Autor",
                "country": "Brasil",
                "cover": "SOFT",
                "stock": 10,
                "daily_fee": "3.00"
            }
        )

        self.assertEqual(response.status_code, 201)

    def test_regular_user_cannot_create_book(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            "/books/",
            {
                "title": "Django",
                "author": "Autor",
                "country": "Brasil",
                "cover": "SOFT",
                "stock": 10,
                "daily_fee": "3.00"
            }
        )

        self.assertEqual(response.status_code, 403)

    def test_admin_can_delete_book(self):

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.delete(
            f"/books/{self.book.id}/"
        )

        self.assertEqual(response.status_code, 204)

    def test_regular_user_can_list_books(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.get("/books/")

        self.assertEqual(response.status_code, 200)

    def test_unauthenticated_user_cannot_create_book(self):

        response = self.client.post(
            "/books/",
            {
                "title": "Django",
                "author": "Autor",
                "country": "Brasil",
                "cover": "SOFT",
                "stock": 10,
                "daily_fee": "3.00"
            }
        )

        self.assertEqual(response.status_code, 401)
