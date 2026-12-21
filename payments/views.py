import stripe

from django.conf import settings
from django.utils import timezone
from django.shortcuts import get_object_or_404

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Payment
from .serializers import PaymentSerializer
from .permissions import IsPaymentOwnerOrAdmin


stripe.api_key = settings.STRIPE_SECRET_KEY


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

        if payment.status == Payment.PaymentStatus.PAID:
            return Response(
                {"detail": "This payment has already been made."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if payment.session_url:
            return Response({
                "session_url": payment.session_url,
                "session_id": payment.session_id
            })

        try:

            session = stripe.checkout.Session.create(
                mode="payment",

                payment_method_types=["card"],

                line_items=[
                    {
                        "price_data": {
                            "currency": "usd",

                            "product_data": {
                                "name": payment.borrowing.book.title,
                            },

                            "unit_amount": int(
                                payment.amount * 100
                            ),
                        },

                        "quantity": 1,
                    }
                ],

                success_url=settings.STRIPE_SUCCESS_URL,
                cancel_url=settings.STRIPE_CANCEL_URL,

                metadata={
                    "payment_id": str(payment.id)
                }
            )

            payment.session_url = session.url
            payment.session_id = session.id

            payment.save(
                update_fields=[
                    "session_url",
                    "session_id"
                ]
            )

            return Response({
                "session_url": session.url,
                "session_id": session.id
            })

        except stripe.StripeError:

            return Response(
                {"detail": "Error creating payment session."},
                status=status.HTTP_502_BAD_GATEWAY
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

        try:

            session = stripe.checkout.Session.retrieve(
                session_id
            )

            if session.payment_status != "paid":

                return Response(
                    {"detail": "Payment not yet confirmed."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if payment.status != Payment.PaymentStatus.PAID:

                from django.db import transaction

                with transaction.atomic():

                    payment = Payment.objects.select_for_update().get(
                        pk=payment.pk
                    )

                    if payment.status != Payment.PaymentStatus.PAID:

                        payment.status = Payment.PaymentStatus.PAID
                        payment.paid_at = timezone.now()

                        payment.save(
                            update_fields=["status", "paid_at"]
                        )

                        from borrowings.tasks import send_telegram_message

                        transaction.on_commit(
                            lambda: send_telegram_message(
                                f"✅ PAYMENT CONFIRMED\n"
                                f"Payment: {payment.id}\n"
                                f"Amount: ${payment.amount}"
                            )
                        )

            return Response({
                "detail": "Payment successfully completed.",
                "payment": PaymentSerializer(payment).data
            })

        except stripe.StripeError:

            return Response(
                {"detail": "Unable to verify payment."},
                status=status.HTTP_502_BAD_GATEWAY
            )


class PaymentCancelView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):

        return Response({
            "detail": "The payment has been canceled."
        })
