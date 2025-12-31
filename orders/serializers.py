from rest_framework import serializers
from .models import Order, OrderItem
from users.models import User
from products.models import Product

class OrderItemSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    quantity = serializers.IntegerField()

    class Meta:
        model = OrderItem
        fields = ["product", "quantity"]

class OrderSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ["id", "user", "created_at", "status", "total", "items"]
        read_only_fields = ["user"]
        extra_kwargs = {"total" : {"required": False}}

    def create(self, validated_data):
        items_data = self.initial_data.get("items", [])
        total = 0
        for item_data in items_data:
            product_id = item_data["product"]
            product_instance = Product.objects.get(pk=product_id)
            quantity = item_data.get("quantity", 1)
            subtotal = product_instance.price * quantity
            total += subtotal
        order = Order.objects.create(**validated_data, total=total)
        for item_data in items_data:
            product_id = item_data["product"]
            product_instance = Product.objects.get(pk=product_id)
            quantity = item_data.get("quantity", 1)
            OrderItem.objects.create(order=order, product=product_instance, quantity=quantity, price=product_instance.price)
        return order