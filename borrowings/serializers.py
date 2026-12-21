from rest_framework import serializers
from .models import Borrowing
from books.models import Book


class BorrowingSerializer(serializers.ModelSerializer):

    book_title = serializers.CharField(
        source="book.title",
        read_only=True
    )

    book_author = serializers.CharField(
        source="book.author",
        read_only=True
    )

    user_email = serializers.EmailField(
        source="user.email",
        read_only=True
    )

    is_active = serializers.BooleanField(
        read_only=True
    )

    is_overdue = serializers.BooleanField(
        read_only=True
    )

    class Meta:
        model = Borrowing

        fields = [
            "id",
            "user",
            "user_email",
            "book",
            "book_title",
            "book_author",
            "borrow_date",
            "expected_return_date",
            "actual_return_date",
            "is_active",
            "is_overdue",
        ]

        read_only_fields = fields


class BorrowingCreateSerializer(serializers.ModelSerializer):

    book = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all()
    )

    class Meta:
        model = Borrowing

        fields = [
            "id",
            "book",
            "expected_return_date",
        ]

        read_only_fields = [
            "id"
        ]

    def validate_expected_return_date(self, value):

        from django.utils import timezone

        if value <= timezone.localdate():
            raise serializers.ValidationError(
                "The return date must be in the future."
            )

        return value
