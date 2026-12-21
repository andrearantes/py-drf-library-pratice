from django.shortcuts import get_object_or_404

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Payment
from .serializers import PaymentSerializer
from .permissions import IsPaymentOwnerOrAdmin
from .services import (
    create_payment_session,
    confirm_payment
)


class PaymentListView(generics.ListAPIView):

    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    queryset = Payment.objects.select_related(
        "borrowing",
        "borrowing__book",
        "borrowing__user"
    ).all()

    def get_queryset(self):

        queryset = super().get_queryset()

        if not self.request.user.is_staff:
            queryset = queryset.filter(
                borrowing__user=self.request.user
            )

        return queryset


class PaymentDetailView(generics.RetrieveAPIView):

    serializer_class = PaymentSerializer

    permission_classes = [
        IsAuthenticated,
        IsPaymentOwnerOrAdmin
    ]

    queryset = Payment.objects.select_related(
        "borrowing",
        "borrowing__book",
        "borrowing__user"
    )


class CreatePaymentSessionView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        payment_id = request.data.get("payment_id")

        payment = get_object_or_404(
            Payment.objects.select_related(
                "borrowing",
                "borrowing__user",
                "borrowing__book"
            ),
            pk=payment_id
        )

        if (
            not request.user.is_staff
            and payment.borrowing.user_id != request.user.id
        ):
            return Response(
                {"detail": "You cannot repay this loan."},
                status=status.HTTP_403_FORBIDDEN
            )

        result = create_payment_session(
            payment_id=payment.id
        )

        return Response(
            result,
            status=status.HTTP_200_OK
        )


class PaymentSuccessView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        session_id = request.query_params.get("session_id")

        if not session_id:
            return Response(
                {"detail": "Session ID required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        payment = get_object_or_404(
            Payment,
            session_id=session_id
        )

        payment = confirm_payment(
            payment_id=payment.id,
            session_id=session_id
        )

        return Response({
            "detail": "Payment successfully completed.",
            "payment": PaymentSerializer(payment).data
        })


class PaymentCancelView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        return Response({
            "detail": "The payment has been canceled."
        })
