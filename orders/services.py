from django.db import transaction

from cart.models import Cart
from catalog.models import Product

from .models import Order, OrderItem


@transaction.atomic
def create_order(user):

    cart = Cart.objects.get(user=user)

    items = cart.items.select_related('product')

    if not items.exists():
        raise Exception("Cart is empty")

    total = 0

    order = Order.objects.create(
        user=user,
        total_amount=0
    )

    for item in items:

        product = item.product

        if product.stock < item.quantity:
            raise Exception(
                f"{product.name} is out of stock"
            )

        product.stock -= item.quantity
        product.save()

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=item.quantity,
            price=product.price
        )

        total += product.price * item.quantity

    order.total_amount = total
    order.save()

    cart.items.all().delete()

    return order