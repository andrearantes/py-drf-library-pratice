from django.db import models


class Payment(models.Model):

    class PaymentStatus(models.TextChoices):
        PENDING = "PENDING", "Pendente"
        PAID = "PAID", "Pago"

    class PaymentType(models.TextChoices):
        PAYMENT = "PAYMENT", "Pagamento"
        FINE = "FINE", "Multa"

    borrowing = models.ForeignKey(
        "borrowings.Borrowing",
        on_delete=models.PROTECT,
        related_name="payments"
    )

    status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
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

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    paid_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Payment {self.id} - {self.status}"
