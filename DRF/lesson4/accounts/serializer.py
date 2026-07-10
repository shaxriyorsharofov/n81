from rest_framework import serializers
from .models import CustomUser
from rest_framework.exceptions import ValidationError


class SignUpSerializer(serializers.ModelSerializer):

    confirm_password = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'id',
            'first_name',
            'last_name',
            'username',
            'email',
            'phone_number',
            'photo',
            'password',
            'confirm_password'
        ]

    def validate(self, data):
        password = data.get('password')
        confirm_password = data.get('confirm_password')

        if password != confirm_password:
            raise ValidationError("Parollar mos emas")

        return data

    def validate_username(self, username):

        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError("Bu username band")

        if username.isdigit():
            raise ValidationError(
                "Username faqat raqamlardan iborat bo'lmasligi kerak"
            )

        if len(username) < 5:
            raise ValidationError(
                "Username kamida 5 ta belgidan iborat bo'lishi kerak"
            )

        if username[0].isdigit():
            raise ValidationError(
                "Username raqam bilan boshlanmasligi kerak"
            )

        if not any(i.isdigit() for i in username):
            raise ValidationError(
                "Username ichida kamida bitta raqam bo'lishi kerak"
            )

        return username
    

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id',
            'first_name',
            'last_name',
            'username',
            'email',
            'phone_number',
            'photo'
        ]
        
class ProfileUpdateSerializer(ProfileSerializer):
    id = serializers.CharField(read_only=True)
    

class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True)
    conf_password = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        conf_password = attrs.get('conf_password')
    
        if old_password == new_password:
            raise ValidationError(
                "Yangi parol eskisi bilan bir xil bolmasin"
            )
            
        if new_password != conf_password:
            raise ValidationError(
                "Yangi parollar mos emas"
            )
        return attrs
            
            
            
        
