from rest_framework import serializers
from .models import Book, Borrowing, Payment


class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = "__all__"


class BorrowingSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(
        source="book.title",
        read_only=True
    )

    user_email = serializers.CharField(
        source="user.email",
        read_only=True
    )

    is_active = serializers.BooleanField(read_only=True)

    class Meta:
        model = Borrowing
        fields = [
            "id",
            "user",
            "user_email",
            "book",
            "book_title",
            "borrow_date",
            "expected_return_date",
            "actual_return_date",
            "is_active",
        ]

        read_only_fields = [
            "user",
            "borrow_date",
            "actual_return_date",
        ]

    def validate_expected_return_date(self, value):
        from django.utils import timezone

        if value <= timezone.localdate():
            raise serializers.ValidationError(
                "The projected date should be later than the current date."
            )

        return value


class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment
        fields = "__all__"
        read_only_fields = ["status", "session_id", "session_url"]
