from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "borrowing",
        "status",
        "payment_type",
        "amount",
        "created_at"
    )

    list_filter = (
        "status",
        "payment_type"
    )

    search_fields = (
        "borrowing__user__email",
        "borrowing__book__title"
    )
