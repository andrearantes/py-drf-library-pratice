from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(
        source="borrowing.book.title",
        read_only=True
    )

    user_email = serializers.EmailField(
        source="borrowing.user.email",
        read_only=True
    )

    class Meta:
        model = Payment
        fields = [
            "id",
            "borrowing",
            "book_title",
            "user_email",
            "status",
            "payment_type",
            "session_url",
            "session_id",
            "amount",
            "created_at",
            "paid_at",
        ]

        read_only_fields = fields
