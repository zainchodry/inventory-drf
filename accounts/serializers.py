from rest_framework import serializers
from . models import *



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(required = True, write_only = True)
    confirm_password = serializers.CharField(required= True, write_only = True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'is_manager', 'is_supplier', 'password', 'confirm_password']

    
    def validate(self, attrs):
        email = attrs.get('email')
        phone = attrs.get('phone')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')


        if User.objects.filter(email = email).exists():
            raise serializers.ValidationError("Email IS Already Exists")
        
        if User.objects.filter(phone = phone).exists():
            raise serializers.ValidationError("Phone Number IS Already Exists")
        
        if password != confirm_password:
            raise serializers.ValidationError("Password IS Not Same")
        
        if len(password) < 8:
            raise serializers.ValidationError("Password IS Greater Than 8 Digits")
        
        return attrs
    



    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user
    



class UserSerilaizer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'is_supplier', 'is_manager']


        
    

