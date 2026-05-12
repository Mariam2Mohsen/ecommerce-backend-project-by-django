from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView

from .models import Order
from .serializers import OrderSerializer
from .services import create_order


class CheckoutAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            order = create_order(request.user)

            serializer = OrderSerializer(order)

            return Response({
                'message': 'Checkout successful',
                'order': serializer.data
            })

        except Exception as e:

            return Response({
                'error': str(e)
            }, status=400)


class OrderHistoryAPIView(ListAPIView):

    serializer_class = OrderSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Order.objects.filter(
            user=self.request.user
        ).order_by('-created_at')