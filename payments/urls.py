from django.urls import path
from .views import (
    PaymentListView,
    PaymentDetailView,
    CreatePaymentSessionView,
    PaymentSuccessView,
    PaymentCancelView
)


urlpatterns = [
    path("", PaymentListView.as_view(),
         name="payment-list"),
    path("<int:pk>/", PaymentDetailView.as_view(),
         name="payment-detail"),
    path("create-session/", CreatePaymentSessionView.as_view(),
         name="create-payment-session"),
    path("success/", PaymentSuccessView.as_view(),
         name="payment-success"),
    path("cancel/", PaymentCancelView.as_view(),
         name="payment-cancel"),
]
