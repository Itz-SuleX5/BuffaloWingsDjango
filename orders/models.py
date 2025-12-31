from django.db import models

from products.models import Product
from users.models import User

# Create your models here.

class Order(models.Model):
    STATUS_RECEIVED = "Recibido"
    STATUS_PREPARING = "Preparando"
    STATUS_ON_THE_WAY = "En camino"
    STATUS_DELIVERED = "Entregado"
    STATUS_CHOICES = [
        (STATUS_RECEIVED, "Recibido"),
        (STATUS_PREPARING, "Preparando"),
        (STATUS_ON_THE_WAY, "En camino"),
        (STATUS_DELIVERED, "Entregado"),
    ]


    user = models.ForeignKey(User, related_name="user", on_delete=models.PROTECT)
    created_at = models.DateTimeField("Creado", auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_RECEIVED)
    total = models.DecimalField("Total", max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Orden #{self.id} - {self.user} - {self.status}"
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name="order_items", on_delete=models.PROTECT)
    quantity = models.PositiveBigIntegerField("Cantidad", default=1)
    price = models.DecimalField("Precio unitario", max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} en Orden # {self.order.id}"