from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone


class Book(models.Model):

    class Cover(models.TextChoices):
        HARD = "HARD", "Hard Cover"
        SOFT = "SOFT", "Soft Cover"

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)

    cover = models.CharField(
        max_length=4,
        choices=Cover.choices
    )

    inventory = models.PositiveIntegerField(default=1)

    daily_rate = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    def __str__(self):
        return self.title


class Borrowing(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="library_borrowings"
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT,
        related_name="borrowings"
    )

    borrow_date = models.DateField(default=timezone.localdate)

    expected_return_date = models.DateField()

    actual_return_date = models.DateField(
        null=True,
        blank=True
    )

    @property
    def is_active(self):
        return self.actual_return_date is None

    def __str__(self):
        return f"{self.user.email} - {self.book.title}"


class Payment(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"

    class PaymentType(models.TextChoices):
        PAYMENT = "PAYMENT", "Payment"
        FINE = "FINE", "Fine"

    borrowing = models.ForeignKey(
        Borrowing,
        on_delete=models.PROTECT,
        related_name="payments"
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    payment_type = models.CharField(
        max_length=10,
        choices=PaymentType.choices
    )

    session_url = models.URLField(
        blank=True,
        null=True
    )

    session_id = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        unique=True
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.borrowing_id} - {self.status}"
