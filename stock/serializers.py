from rest_framework import serializers
from .models import StockTransaction
from products.serializers import ProductSerializer
from suppliers.serializers import SupplierSerializer



class StockTransactionSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    supplier = SupplierSerializer(read_only=True)

    product_id = serializers.PrimaryKeyRelatedField(queryset=StockTransaction._meta.get_field('product').related_model.objects.all(), source='product', write_only=True)
    supplier_id = serializers.PrimaryKeyRelatedField(queryset=StockTransaction._meta.get_field('supplier').related_model.objects.all(), source='supplier', write_only=True, required=False, allow_null=True)

    class Meta:
        model = StockTransaction
        fields = [
            'id', 'product', 'supplier', 'user', 'action',
            'quantity', 'note', 'created_at', 'product_id', 'supplier_id'
        ]
        read_only_fields = ['user', 'created_at']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            validated_data['user'] = request.user
        return super().create(validated_data)
