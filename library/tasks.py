from celery import shared_task


@shared_task
def notify_new_borrowing(borrowing_id):
    print(f"Novo empréstimo criado: {borrowing_id}")
