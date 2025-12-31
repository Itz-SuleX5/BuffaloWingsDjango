from rest_framework import serializers
from .models import Category, Product
from decimal import Decimal

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]

class ProductSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    price = serializers.DecimalField(max_digits=10, decimal_places = 2)

    class Meta:
        model = Product
        fields = ["id", "category", "name", "description", "img_url", "price"]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        price_val = rep.get("price")
        if isinstance(price_val, (float, Decimal)):
            rep["price"] = f"{Decimal(price_val):.2f}"
        else: 
            try:
                rep["price"] = f"{Decimal(rep['price']):.2f}"
            except Exception:
                rep["price"] = rep.get("price")
        return rep