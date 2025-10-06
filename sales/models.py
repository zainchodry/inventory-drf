from django.db import models
from accounts.models import User
from products.models import Product
from suppliers.models import Supplier
from stock.models import StockTransaction

class Purchase(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, related_name='purchases')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='purchases')
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

        # Automatically record Stock IN
        if not StockTransaction.objects.filter(
            product=self.product,
            quantity=self.quantity,
            action='IN',
            note=f"Purchase #{self.id}"
        ).exists():
            StockTransaction.objects.create(
                product=self.product,
                supplier=self.supplier,
                user=self.created_by,
                action='IN',
                quantity=self.quantity,
                note=f"Purchase #{self.id}"
            )

    def __str__(self):
        return f"Purchase #{self.id} - {self.product.name}"


class Sale(models.Model):
    customer_name = models.CharField(max_length=200)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

        # Automatically record Stock OUT
        if not StockTransaction.objects.filter(
            product=self.product,
            quantity=self.quantity,
            action='OUT',
            note=f"Sale #{self.id}"
        ).exists():
            StockTransaction.objects.create(
                product=self.product,
                user=self.created_by,
                action='OUT',
                quantity=self.quantity,
                note=f"Sale #{self.id}"
            )

    def __str__(self):
        return f"Sale #{self.id} - {self.product.name}"
