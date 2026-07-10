from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from cbv_apiview.models import Product
from cbv_apiview.serializer import ProductSerialzier
from rest_framework.generics import GenericAPIView, ListAPIView, CreateAPIView, DestroyAPIView, RetrieveAPIView, UpdateAPIView, RetrieveUpdateDestroyAPIView, ListCreateAPIView




class ProductListView(ListAPIView):
    serializer_class = ProductSerialzier
    queryset = Product.objects.all()





class ProductCReateView(CreateAPIView):
    serializer_class = ProductSerialzier
    queryset = Product.objects.all()




class ProductDetailView(RetrieveAPIView):
    serializer_class = ProductSerialzier
    queryset = Product.objects.all()


class ProductDeleteView(DestroyAPIView):
    serializer_class = ProductSerialzier
    queryset = Product.objects.all()


class ProductUpdateView(UpdateAPIView):
    serializer_class = ProductSerialzier
    queryset = Product.objects.all()



# def resopnse_model(msg, status_code, data=None):
#     return Response({
#         'msg': msg,
#         'status': status_code,
#         'data': data
#     })



# class ListCreateProductView(GenericAPIView):
#     serializer_class = ProductSerialzier
#     queryset = Product.objects.all()
    
#     def get(self, request):
#         serializer = self.get_serializer(self.get_queryset(), many=True)
        
#         return resopnse_model('Product list', status.HTTP_200_OK, serializer.data)
    
#     def post(self, request):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
        
#         return resopnse_model('Product created', status.HTTP_201_CREATED, serializer.data)
    
    
# class UpdateDeleteDetailProductView(GenericAPIView):
#     serializer_class = ProductSerialzier
    
#     def get_object(self, pk):
#         product = Product.objects.filter(pk=pk).first()
#         if not product:
#             raise ValidationError({
#                 'error': 'Product not found',
#                 'status': status.HTTP_204_NO_CONTENT
#             })
#         return product

#     def get(self, request, pk):
#         product = self.get_object(pk)
#         serializer = self.get_serializer(product)
#         return resopnse_model('Product detail', status.HTTP_200_OK, serializer.data)

#     def delete(self, request, pk):
#         product = self.get_object(pk)
#         product.delete()
#         return resopnse_model('Product delete', status.HTTP_204_NO_CONTENT)

#     def put(self, request, pk):
#         product = self.get_object(pk)
#         serializer = self.get_serializer(instance=product, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()

#         return resopnse_model('Product update(put)', status.HTTP_200_OK, serializer.data)

#     def patch(self, request, pk):
#         product = self.get_object(pk)
#         serializer = self.get_serializer(instance=product, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()

#         return resopnse_model('Product update(patch)', status.HTTP_200_OK, serializer.data)
