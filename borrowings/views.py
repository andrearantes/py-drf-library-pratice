from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from books.models import Book
from .models import Borrowing
from .serializers import (
    BorrowingSerializer,
    BorrowingCreateSerializer
)
from .permissions import (
    IsAuthenticatedBorrowing,
    IsOwnerOrAdmin
)
from .tasks import notify_new_borrowing


class BorrowingViewSet(viewsets.ModelViewSet):

    queryset = Borrowing.objects.select_related(
        "book",
        "user"
    ).all()

    permission_classes = [
        IsAuthenticatedBorrowing,
        IsOwnerOrAdmin
    ]

    def get_serializer_class(self):

        if self.action == "create":
            return BorrowingCreateSerializer

        return BorrowingSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user

        if not user.is_staff:
            queryset = queryset.filter(user=user)

        else:
            user_id = self.request.query_params.get("user_id")

            if user_id:
                queryset = queryset.filter(user_id=user_id)

        is_active = self.request.query_params.get("is_active")

        if is_active is not None:

            if is_active.lower() == "true":
                queryset = queryset.filter(
                    actual_return_date__isnull=True
                )

            elif is_active.lower() == "false":
                queryset = queryset.filter(
                    actual_return_date__isnull=False
                )

        return queryset

    def get_object(self):

        obj = get_object_or_404(
            self.get_queryset(),
            pk=self.kwargs["pk"]
        )

        self.check_object_permissions(
            self.request,
            obj
        )

        return obj

    @transaction.atomic
    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        book_id = serializer.validated_data["book"].id

        book = Book.objects.select_for_update().get(
            pk=book_id
        )

        if book.stock <= 0:

            return Response(
                {"detail": "Book currently out of stock."},
                status=status.HTTP_400_BAD_REQUEST
            )

        book.stock -= 1
        book.save(update_fields=["stock"])

        borrowing = Borrowing.objects.create(
            user=request.user,
            book=book,
            expected_return_date=serializer.validated_data[
                "expected_return_date"
            ]
        )

        transaction.on_commit(
            lambda: notify_new_borrowing.delay(borrowing.id)
        )

        output = BorrowingSerializer(
            borrowing,
            context=self.get_serializer_context()
        )

        return Response(
            output.data,
            status=status.HTTP_201_CREATED
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="return"
    )
    @transaction.atomic
    def return_book(self, request, pk=None):

        borrowing = self.get_object()

        borrowing = Borrowing.objects.select_for_update().get(
            pk=borrowing.pk
        )

        if borrowing.actual_return_date is not None:

            return Response(
                {
                    "detail": "This loan has already been returned.."
                },
                status=status.HTTP_400_BAD_REQUEST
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

        return Response(
            {
                "detail": "Book returned successfully.",
                "borrowing": BorrowingSerializer(
                    borrowing
                ).data
            },
            status=status.HTTP_200_OK
        )
