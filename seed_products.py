import django
import os
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'BuffaloWings.settings')
django.setup()

from products.models import Product, Category

with open('products.json', encoding='utf-8') as f:
    products_json = json.load(f)

for prod in products_json:
    category_obj, _ = Category.objects.get_or_create(id=prod["category"], defaults={"name": f"Categoria {prod['category']}"})
    Product.objects.create(
        category=category_obj,
        name=prod["name"],
        description=prod["description"],
        img_url=prod["img_url"],
        price=prod["price"]
    )

print("Productos insertados correctamentee")