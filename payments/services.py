import stripe
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError, APIException
from .models import Payment


stripe.api_key = settings.STRIPE_SECRET_KEY


def create_payment_session(*, payment_id):

    payment = Payment.objects.select_related(
        "borrowing__book"
    ).get(pk=payment_id)

    if payment.status == Payment.PaymentStatus.PAID:
        raise ValidationError(
            "This payment has already been made."
        )

    if payment.session_url:
        return {
            "session_url": payment.session_url,
            "session_id": payment.session_id
        }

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

        return {
            "session_url": session.url,
            "session_id": session.id
        }

    except stripe.StripeError as exc:
        raise APIException(
            "Error creating payment session."
        ) from exc

@transaction.atomic
def confirm_payment(*, payment_id, session_id):

    payment = Payment.objects.select_for_update().get(
        pk=payment_id,
        session_id=session_id
    )

    if payment.status == Payment.PaymentStatus.PAID:
        return payment

    try:
        session = stripe.checkout.Session.retrieve(
            session_id
        )

    except stripe.StripeError as exc:
        raise APIException(
            "Unable to verify payment."
        ) from exc

    if session.payment_status != "paid":
        raise ValidationError(
            "Payment not yet confirmed."
        )

    # Verify that the Stripe session belongs to this payment.
    if session.metadata.get("payment_id") != str(payment.id):
        raise ValidationError(
            "Payment session does not match the payment."
        )

    payment.status = Payment.PaymentStatus.PAID
    payment.paid_at = timezone.now()

    payment.save(
        update_fields=[
            "status",
            "paid_at"
        ]
    )

    return payment
