import os

from celery import Celery
from celery.schedules import crontab


os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "library.settings"
)

app = Celery("library")

app.config_from_object(
    "django.conf:settings",
    namespace="CELERY"
)

app.autodiscover_tasks()

app.conf.beat_schedule = {
    "check-overdue-borrowings-every-day": {
        "task": "borrowings.tasks.check_overdue_borrowings",
        "schedule": crontab(hour=8, minute=0),
    },
}
