from django.db import transaction
from django.utils import timezone
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ValidationError
from books.models import Book
from .models import Borrowing
from .tasks import notify_new_borrowing


@transaction.atomic
def create_borrowing(*, user, book_id, expected_return_date):

    book = Book.objects.select_for_update().filter(
        pk=book_id
    ).first()

    if book is None:
        raise ValidationError({
            "book": "Book not found."
        })

    if book.stock <= 0:
        raise ValidationError({
            "book": "Book currently out of stock."
        })

    book.stock -= 1

    book.save(update_fields=["stock"])

    borrowing = Borrowing.objects.create(
        user=user,
        book=book,
        expected_return_date=expected_return_date
    )

    transaction.on_commit(
        lambda: notify_new_borrowing.delay(borrowing.id)
    )

    return borrowing


@transaction.atomic
def return_borrowing(*, borrowing_id):

    borrowing = get_object_or_404(
        Borrowing.objects.select_for_update(),
        pk=borrowing_id
    )

    if not borrowing.is_active:
        raise ValidationError(
            "This loan has already been returned."
        )

    book = Book.objects.select_for_update().get(
        pk=borrowing.book_id
    )

    borrowing.actual_return_date = timezone.localdate()

    borrowing.save(
        update_fields=["actual_return_date"]
    )

    book.stock += 1

    book.save(
        update_fields=["stock"]
    )

    return borrowing
