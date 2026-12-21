from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from config.permissions import IsOwnerOrAdmin
from .models import Borrowing
from .serializers import (
    BorrowingSerializer,
    BorrowingCreateSerializer
)
from .services import (
    create_borrowing,
    return_borrowing
)


class BorrowingViewSet(viewsets.ModelViewSet):

    queryset = Borrowing.objects.select_related(
        "book",
        "user"
    ).all()

    permission_classes = [
        IsAuthenticated,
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
                queryset = queryset.filter(
                    user_id=user_id
                )

        is_active = self.request.query_params.get("is_active")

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

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        borrowing = create_borrowing(
            user=request.user,
            book_id=serializer.validated_data["book"].id,
            expected_return_date=serializer.validated_data[
                "expected_return_date"
            ]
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
    def return_book(self, request, pk=None):

        borrowing = self.get_object()

        borrowing = return_borrowing(
            borrowing_id=borrowing.id
        )

        return Response(
            {
                "detail": "Book returned successfully.",
                "borrowing": BorrowingSerializer(
                    borrowing,
                    context=self.get_serializer_context()
                ).data
            },
            status=status.HTTP_200_OK
        )
