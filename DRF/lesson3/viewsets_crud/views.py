from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from cbv_apiview.models import Product
from cbv_apiview.serializer import ProductSerialzier
from rest_framework.viewsets import ViewSet, ModelViewSet
from rest_framework.exceptions import ValidationError
# Create your views here.

class ProductCRUD(ModelViewSet):   
    queryset = Product.objects.all()
    serializer_class  = ProductSerialzier
     





# class ProductCRUD(ViewSet):    
    
#     def list(self, request):
#         product = Product.objects.all()
#         serializer = ProductSerialzier(product, many=True)
#         return Response({
#             'msg': 'Product list',
#             'status': status.HTTP_200_OK,
#             'count': product.count(),
#             'data': serializer.data
#         })
        
#     def create(self, request):
#         serializer = ProductSerialzier(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
        
#         return Response({
#             'msg': 'Product created',
#             'status': status.HTTP_201_CREATED,
#             'data': serializer.data
#         })
        
        
#     def destroy(self, request, pk):
#         product = Product.objects.filter(pk=pk).first()
        
#         if not product:
#             raise ValidationError({
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'msg': 'Product not found'
#             })
            
#         product.delete()
        
#         return Response({
#             'msg': 'Product deleted',
#             'status': status.HTTP_204_NO_CONTENT,
#         })
        
#     def update(self, request, pk):
#         product = Product.objects.filter(pk=pk).first()
        
#         if not product:
#             raise ValidationError({
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'msg': 'Product not found'
#             })
            
#         serialzier = ProductSerialzier(data=request.data, instance=product)
#         serialzier.is_valid(raise_exception=True)
#         serialzier.save()
        
#         return Response({
#             'msg': 'Product updated',
#             'status': status.HTTP_200_OK,
#         })
    
#     def partial_update(self, request, pk):
#         product = Product.objects.filter(pk=pk).first()
        
#         if not product:
#             raise ValidationError({
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'msg': 'Product not found'
#             })
            
#         serialzier = ProductSerialzier(data=request.data, instance=product, partial=True)
#         serialzier.is_valid(raise_exception=True)
#         serialzier.save()
        
#         return Response({
#             'msg': 'Product partial updated',
#             'status': status.HTTP_200_OK
#         })
        
#     def retrieve(self, request, pk):
#         product = Product.objects.filter(pk=pk).first()
        
#         if not product:
#             raise ValidationError({
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'msg': 'Product not found'
#             })
            
#         serializer = ProductSerialzier(product)
            
#         return Response({
#             'msg': 'Product detail',
#             'status': status.HTTP_200_OK,
#             'data': serializer.data
#         })
        
    
        
        
        
    