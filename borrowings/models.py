from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone


class Borrowing(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="user_borrowings"
    )

    book = models.ForeignKey(
        "books.Book",
        on_delete=models.PROTECT,
        related_name="borrowings"
    )

    borrow_date = models.DateField(
        default=timezone.localdate
    )

    expected_return_date = models.DateField()

    actual_return_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):

        if (
            self.expected_return_date
            and self.borrow_date
            and self.expected_return_date <= self.borrow_date
        ):
            raise ValidationError(
                "The scheduled return date must be after the loan date.."
            )

        if (
            self.actual_return_date
            and self.actual_return_date < self.borrow_date
        ):
            raise ValidationError(
                "The actual return cannot take place before the loan.."
            )

    @property
    def is_active(self):
        return self.actual_return_date is None

    @property
    def is_overdue(self):
        return (
            self.is_active
            and self.expected_return_date <= timezone.localdate()
        )

    def __str__(self):
        return f"{self.user.email} - {self.book.title}"
