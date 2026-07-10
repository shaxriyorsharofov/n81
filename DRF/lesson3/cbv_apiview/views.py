from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from .models import Product
from .serializer import ProductSerialzier
from rest_framework.views import APIView
# Create your views here.


class ListCreateProductViev(APIView):
    def post(self, request):
        serializer = ProductSerialzier(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'CReated product',
            'status': status.HTTP_201_CREATED,
            'product': serializer.data
        })
        
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerialzier(products, many=True)
        
        return Response({
            'msg': 'List product',
            'count': products.count(),
            'status': status.HTTP_200_OK,
            'list': serializer.data
        })
        
        


class UpdateDetailDeleteView(APIView):
    def get_object(self, pk):   
        product = Product.objects.filter(pk=pk).first()        
        if not product:
            raise ValidationError(
                {'msg': "Product not found",
                 "status": status.HTTP_204_NO_CONTENT}
            )
        return product
            
            
    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerialzier(product)
        
        return Response({
            'msg': 'product detail ',
            'status': status.HTTP_200_OK,
            'product': serializer.data
        })
        
        
    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerialzier(instance=product, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'product updated ',
            'status': status.HTTP_200_OK,
            'product': serializer.data
        })
        
    def patch(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerialzier(instance = product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'product updated ',
            'status': status.HTTP_200_OK,
            'product': serializer.data
        })
    
    def delete(self, request, pk):
        product = self.get_object(pk)
        
        product.delete()
                
        return Response({
            'msg': 'product deleted ',
            'status': status.HTTP_204_NO_CONTENT
        })

