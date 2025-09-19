from django.shortcuts import render
from rest_framework import viewsets
from cart.models import Cart, CartItem
from cart.serializers import CartItemSerializer, CartSerializer
from orders.permissions import IsAdminOrOwner
from rest_framework.permissions import IsAuthenticated


# Create your views here.
class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [IsAdminOrOwner]


    def get_permissions(self):
        if self.action in ["create"]:
            self.permission_classes = [IsAuthenticated]

        return super().get_permissions()


    def perform_create(self, serializer):
        serializer.save(profile=self.request.user.profile)



class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [IsAdminOrOwner]


    def get_permissions(self):
        if self.action in ["create"]:
            self.permission_classes = [IsAuthenticated]

        return super().get_permissions()   
    
    
    def perform_create(self, serializer):
        serializer.save(cart=self.request.user.profile.profile_cart)