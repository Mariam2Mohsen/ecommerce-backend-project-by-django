from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Cart, CartItem
from .serializers import CartSerializer

from catalog.models import Product


class CartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart, created = Cart.objects.get_or_create(
            user=request.user
        )

        serializer = CartSerializer(cart)

        return Response(serializer.data)


class AddToCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get('product_id')

        quantity = int(request.data.get('quantity', 1))

        product = Product.objects.get(id=product_id)

        if product.stock < quantity:
            return Response({
                'error': 'Not enough stock'
            }, status=400)

        cart, created = Cart.objects.get_or_create(
            user=request.user
        )

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product
        )

        if not created:
            item.quantity += quantity
        else:
            item.quantity = quantity

        item.save()

        return Response({
            'message': 'Item added to cart'
        })


class RemoveFromCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):

        cart = Cart.objects.get(user=request.user)

        item = CartItem.objects.get(
            id=item_id,
            cart=cart
        )

        item.delete()

        return Response({
            'message': 'Item removed'
        })