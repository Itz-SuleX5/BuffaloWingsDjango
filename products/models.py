from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

# Create your models here.

class Category(models.Model):
    name = models.CharField("Nombre", max_length=120, unique=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, related_name="products", on_delete=models.PROTECT)
    name = models.CharField("Nombre", max_length=255)
    description = models.CharField("Descripcion", blank=True)
    img_url = models.URLField("Imagen (URL)", max_length=1000, blank=True)
    price = models.DecimalField("Precio", max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.00"))])
    created_at = models.DateTimeField("Creado", auto_now_add=True)
    updated_at = models.DateField("Actualizado", auto_now=True)

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
    
    @property
    def category_name(self) -> str:
        return self.category.name if self.category_id else "La categoría no existe"
    
    def to_dict(self) -> dict:
        return {
            "category": self.category_id,
            "name": self.name,
            "description": self.description,
            "img_url": self.img_url,
            "price": f"{self.price:.2f}" if self.price is not None else "0.00",
        }