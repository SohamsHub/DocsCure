from rest_framework import viewsets
from products.models import ProductStore,Product,ProductReview
from products.serializers import ProductSerializer, ProductStoreSerializer,ProductReviewSerializer
from rest_framework.permissions import IsAdminUser,AllowAny,IsAuthenticated


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminUser]



class ProductStoreViewSet(viewsets.ModelViewSet):
    queryset = ProductStore.objects.all()
    serializer_class = ProductStoreSerializer
    permission_classes = [IsAdminUser]  


    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        
        return super().get_permissions()


class ProductReviewSet(viewsets.ModelViewSet):
    queryset = ProductReview.objects.all()
    serializer_class = ProductReviewSerializer
    permission_classes = [IsAuthenticated]


    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return super().get_permissions()


    def perform_create(self, serializer):
        serializer.save(profile=self.request.user.profile)