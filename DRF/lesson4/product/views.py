from django.shortcuts import render
from .models import Product
from rest_framework.exceptions import ValidationError
from rest_framework.viewsets import ViewSet
from rest_framework import status, permissions
from .serializers import ProductsSerializer
from rest_framework.response import Response
from accounts.permissions import IsOwnerOrAdmin
# Create your views here.


class CreateProduct(ViewSet):
    permission_classes = [permissions.IsAuthenticated]
    
    def create(self, request):
        serializer = ProductsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            'msg': 'Product created',
            'status': status.HTTP_201_CREATED
        })
        
        
class ListProduct(ViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def list(self, request):
        products = Product.objects.all()
        serializer = ProductsSerializer(data=products, many=True)

        return Response({
            'msg': 'Product list',
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        

class UpdateProduct(ViewSet):
    permission_classes = [IsOwnerOrAdmin]
    
    def partial_update(self, request, pk):
        product = Product.objects.get(pk=pk)
        serializer = ProductsSerializer(instance=product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'Product updated',
            'status': status.HTTP_200_OK,
            'product': serializer.data
        })
        
        
class MyProducts(ViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    def list(self, request):
        user = request.user
        # products = Product.objects.filter(user=request.user)
        products = user.products.all()