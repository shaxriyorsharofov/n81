from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
# Create your views here.


@api_view(['GET'])
def test(request):
    return Response({
        "msg":"Test func",
        'status': status.HTTP_200_OK
    })
    
    
@api_view(['POST'])
def test1(request):
    data = request.data
    name = data.get('name')
    age = data.get('age')
    city = data.get('city')
    return Response({
        "name": name,
        "age": age,
        "city": city
    })