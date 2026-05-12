from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from orders.models import Order
from .models import Payment
import uuid


class InitializePaymentAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        order_id = request.data.get('order_id')

        order = Order.objects.get(
            id=order_id,
            user=request.user
        )

        payment = Payment.objects.create(
            order=order,
            transaction_id=str(uuid.uuid4()),
            amount=order.total_amount,
            status='pending'
        )

        return Response({
            "message": "Payment initialized",
            "transaction_id": payment.transaction_id
        })
    
    

class PaymentWebhookAPIView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        transaction_id = request.data.get('transaction_id')
        status = request.data.get('status')

        payment = Payment.objects.get(
            transaction_id=transaction_id
        )

        # prevent double processing
        if payment.status == 'success':
            return Response({"message": "Already processed"})

        payment.status = status
        payment.save()

        if status == 'success':
            payment.order.status = 'paid'
            payment.order.save()

        return Response({"message": "Webhook processed"})    