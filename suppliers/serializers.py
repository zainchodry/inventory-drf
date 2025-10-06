from rest_framework import serializers
from .models import Supplier
from accounts.serializers import UserSerilaizer

class SupplierSerializer(serializers.ModelSerializer):
    user = UserSerilaizer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=Supplier.objects.all(), source='user', write_only=True, required=False)

    class Meta:
        model = Supplier
        fields = ['id', 'name', 'company_name', 'email', 'phone', 'address', 'created_at', 'user', 'user_id']
