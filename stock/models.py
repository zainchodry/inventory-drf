from django.db import models
from products.models import Product
from accounts.models import User
from suppliers.models import Supplier

class StockTransaction(models.Model):
    STOCK_ACTIONS = (
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
    )

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stock_transactions')
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=3, choices=STOCK_ACTIONS)
    quantity = models.PositiveIntegerField()
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.action} ({self.quantity})"

    def save(self, *args, **kwargs):
        """Override save to automatically update product quantity"""
        if self.pk is None:  # only when creating
            if self.action == 'IN':
                self.product.quantity += self.quantity
            elif self.action == 'OUT':
                if self.product.quantity >= self.quantity:
                    self.product.quantity -= self.quantity
                else:
                    raise ValueError("Not enough stock to perform this action.")
            self.product.save()
        super().save(*args, **kwargs)



