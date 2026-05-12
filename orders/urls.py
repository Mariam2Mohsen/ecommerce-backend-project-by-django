from django.urls import path

from .views import (
    CheckoutAPIView,
    OrderHistoryAPIView
)

urlpatterns = [
    path('checkout/', CheckoutAPIView.as_view()),
    path('history/', OrderHistoryAPIView.as_view()),
]