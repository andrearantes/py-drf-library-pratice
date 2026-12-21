import requests
from celery import shared_task
from django.conf import settings
from django.utils import timezone
from .models import Borrowing


def send_telegram_message(message):

    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID

    if not token or not chat_id:
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": chat_id,
            "text": message
        },
        timeout=10
    )

    response.raise_for_status()

    return True


@shared_task
def notify_new_borrowing(borrowing_id):

    borrowing = Borrowing.objects.select_related(
        "user",
        "book"
    ).get(pk=borrowing_id)

    message = (
        "📚 NEW LOAN\n\n"
        f"User: {borrowing.user.email}\n"
        f"Book: {borrowing.book.title}\n"
        f"Author: {borrowing.book.author}\n"
        f"Loan date: {borrowing.borrow_date}\n"
        f"Expected return: {borrowing.expected_return_date}"
    )

    send_telegram_message(message)


@shared_task
def check_overdue_borrowings():

    today = timezone.localdate()

    overdue = Borrowing.objects.filter(
        expected_return_date__lte=today,
        actual_return_date__isnull=True
    ).select_related(
        "user",
        "book"
    )

    if not overdue.exists():

        send_telegram_message(
            "No overdue loans today!"
        )

        return

    for borrowing in overdue:

        message = (
            "⚠️ OVERDUE LOAN\n\n"
            f"User: {borrowing.user.email}\n"
            f"Book: {borrowing.book.title}\n"
            f"Expected date: {borrowing.expected_return_date}\n"
            f"Current date: {today}"
        )

        send_telegram_message(message)
