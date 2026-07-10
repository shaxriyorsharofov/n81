from rest_framework import serializers
from products.models import Product
from rest_framework.exceptions import ValidationError


class ProductSerizliazer(serializers.ModelSerializer):
    
    class Meta:
        model = Product
        fields = '__all__'
        
    def validate(self, data):
        title = data.get('title')
        if title.isdigit():
            raise ValidationError({'error': "title son bolmasligi kerak"})
        return data
    
    def validate_price(self, value):
        if value < 0:
            raise ValidationError({'error': "Narxni togri kiriting"})
        
        return value
    
    
    def validate_desc(self, desc):
        if desc.isdigit():
            raise ValidationError({'error': "izoh raqamlardan iborat bolasin"})
        
        return desc
        
