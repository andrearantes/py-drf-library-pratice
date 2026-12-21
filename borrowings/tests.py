from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.utils import timezone

from rest_framework.test import APIClient

from users.models import User
from books.models import Book
from borrowings.models import Borrowing


class BorrowingAPITest(TestCase):

    def setUp(self):

        self.client = APIClient()

        self.user = User.objects.create_user(
            email="user@test.com",
            password="12345678"
        )

        self.admin = User.objects.create_user(
            email="admin@test.com",
            password="12345678",
            is_staff=True
        )

        self.book = Book.objects.create(
            title="Python",
            author="Autor",
            country="Brasil",
            cover="HARD",
            stock=2,
            daily_fee=Decimal("2.00")
        )

        self.client.force_authenticate(
            user=self.user
        )

    def test_create_borrowing_reduces_stock(self):

        response = self.client.post(
            "/borrowings/",
            {
                "book": self.book.id,
                "expected_return_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat()
            }
        )

        self.assertEqual(response.status_code, 201)

        self.book.refresh_from_db()

        self.assertEqual(self.book.stock, 1)

    def test_cannot_borrow_without_stock(self):

        self.book.stock = 0
        self.book.save()

        response = self.client.post(
            "/borrowings/",
            {
                "book": self.book.id,
                "expected_return_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat()
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertFalse(
            Borrowing.objects.filter(
                user=self.user,
                book=self.book
            ).exists()
        )

    def test_return_book_increases_stock(self):

        borrowing = Borrowing.objects.create(
            user=self.user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            )
        )

        self.book.stock = 1
        self.book.save()

        response = self.client.post(
            f"/borrowings/{borrowing.id}/return/"
        )

        self.assertEqual(response.status_code, 200)

        self.book.refresh_from_db()
        borrowing.refresh_from_db()

        self.assertEqual(self.book.stock, 2)

        self.assertEqual(
            borrowing.actual_return_date,
            timezone.localdate()
        )

    def test_cannot_return_book_twice(self):

        borrowing = Borrowing.objects.create(
            user=self.user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            ),
            actual_return_date=timezone.localdate()
        )

        response = self.client.post(
            f"/borrowings/{borrowing.id}/return/"
        )

        self.assertEqual(response.status_code, 400)

    def test_user_cannot_see_other_user_borrowing(self):

        other_user = User.objects.create_user(
            email="other@test.com",
            password="12345678"
        )

        borrowing = Borrowing.objects.create(
            user=other_user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            )
        )

        response = self.client.get(
            f"/borrowings/{borrowing.id}/"
        )

        self.assertEqual(response.status_code, 404)

    def test_admin_can_see_all_borrowings(self):

        other_user = User.objects.create_user(
            email="other@test.com",
            password="12345678"
        )

        borrowing = Borrowing.objects.create(
            user=other_user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            )
        )

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.get(
            f"/borrowings/{borrowing.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_user_cannot_return_other_user_borrowing(self):

        other_user = User.objects.create_user(
            email="other@test.com",
            password="12345678"
        )

        borrowing = Borrowing.objects.create(
            user=other_user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            )
        )

        response = self.client.post(
            f"/borrowings/{borrowing.id}/return/"
        )

        self.assertEqual(response.status_code, 404)

        self.book.refresh_from_db()

        self.assertEqual(self.book.stock, 2)

    def test_cannot_create_borrowing_with_past_date(self):

        response = self.client.post(
            "/borrowings/",
            {
                "book": self.book.id,
                "expected_return_date": (
                    timezone.localdate() - timedelta(days=1)
                ).isoformat()
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_cannot_create_borrowing_with_today_date(self):

        response = self.client.post(
            "/borrowings/",
            {
                "book": self.book.id,
                "expected_return_date": (
                    timezone.localdate()
                ).isoformat()
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_admin_can_filter_borrowings_by_user(self):

        Borrowing.objects.create(
            user=self.user,
            book=self.book,
            expected_return_date=(
                timezone.localdate() + timedelta(days=7)
            )
        )

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.get(
            f"/borrowings/?user_id={self.user.id}"
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["count"],
            1
        )

    def test_invalid_is_active_filter(self):

        response = self.client.get(
            "/borrowings/?is_active=invalid"
        )

        self.assertEqual(response.status_code, 400)
