from django.shortcuts import render
from rest_framework import generics, permissions
from . models import *
from . serializers import *




class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]




class UserView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerilaizer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
    

