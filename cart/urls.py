from django.urls import path

from .views import (
    CartAPIView,
    AddToCartAPIView,
    RemoveFromCartAPIView
)

urlpatterns = [
    path('', CartAPIView.as_view()),
    path('add/', AddToCartAPIView.as_view()),
    path(
        'remove/<int:item_id>/',
        RemoveFromCartAPIView.as_view()
    ),
]