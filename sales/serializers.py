from rest_framework import serializers
from .models import Purchase, Sale
from products.serializers import ProductSerializer
from suppliers.serializers import SupplierSerializer

class PurchaseSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    supplier = SupplierSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Purchase._meta.get_field('product').related_model.objects.all(), source='product', write_only=True)
    supplier_id = serializers.PrimaryKeyRelatedField(queryset=Purchase._meta.get_field('supplier').related_model.objects.all(), source='supplier', write_only=True)

    class Meta:
        model = Purchase
        fields = ['id', 'supplier', 'product', 'quantity', 'unit_price', 'total_price', 'created_by', 'created_at', 'product_id', 'supplier_id']
        read_only_fields = ['created_by', 'total_price', 'created_at']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            validated_data['created_by'] = request.user
        return super().create(validated_data)


class SaleSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Sale._meta.get_field('product').related_model.objects.all(), source='product', write_only=True)

    class Meta:
        model = Sale
        fields = ['id', 'customer_name', 'product', 'quantity', 'unit_price', 'total_price', 'created_by', 'created_at', 'product_id']
        read_only_fields = ['created_by', 'total_price', 'created_at']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            validated_data['created_by'] = request.user
        return super().create(validated_data)
