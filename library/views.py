from django.db import transaction
from django.utils import timezone
from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .tasks import notify_new_borrowing
from .models import Book, Borrowing
from .serializers import BookSerializer, BorrowingSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]


class BorrowingViewSet(viewsets.ModelViewSet):
    serializer_class = BorrowingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Borrowing.objects.select_related(
            "book", "user"
        ).all()

        user_id = self.request.query_params.get("user_id")
        is_active = self.request.query_params.get("is_active")

        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)

        elif user_id:
            queryset = queryset.filter(user_id=user_id)

        if is_active is not None:
            if is_active.lower() not in ("true", "false"):
                raise ValidationError({
                    "is_active": "Enter true or false."
                })

            queryset = queryset.filter(
                actual_return_date__isnull=(
                    is_active.lower() == "true"
                )
            )

        return queryset

    @transaction.atomic
    def perform_create(self, serializer):
        book_id = serializer.validated_data["book"].id

        book = Book.objects.select_for_update().get(
            id=book_id
        )

        if book.inventory < 1:
            raise ValidationError(
                "Book out of stock."
            )

        book.inventory -= 1
        book.save(update_fields=["inventory"])

        borrowing = serializer.save(user=self.request.user)

        transaction.on_commit(
            lambda: notify_new_borrowing.delay(borrowing.id)
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="return"
    )
    @transaction.atomic
    def return_book(self, request, pk=None):
        borrowing = get_object_or_404(
            Borrowing.objects.select_for_update().select_related("book"),
            pk=pk
        )

        if not request.user.is_staff and borrowing.user != request.user:
            return Response(
                {"detail": "You cannot return this loan."},
                status=status.HTTP_403_FORBIDDEN
            )

        if not borrowing.is_active:
            return Response(
                {"detail": "This book has already been returned."},
                status=status.HTTP_400_BAD_REQUEST
            )

        borrowing.actual_return_date = timezone.localdate()
        borrowing.save(update_fields=["actual_return_date"])

        book = Book.objects.select_for_update().get(
            pk=borrowing.book_id
        )

        book.inventory += 1
        book.save(update_fields=["inventory"])

        return Response(
            BorrowingSerializer(borrowing).data,
            status=status.HTTP_200_OK
        )
