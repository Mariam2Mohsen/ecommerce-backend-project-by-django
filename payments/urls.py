from django.urls import path
from .views import InitializePaymentAPIView, PaymentWebhookAPIView

urlpatterns = [
    path('init/', InitializePaymentAPIView.as_view()),
    path('webhook/', PaymentWebhookAPIView.as_view()),
]