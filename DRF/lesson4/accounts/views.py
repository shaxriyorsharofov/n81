from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
from .serializer import SignUpSerializer, ProfileSerializer, ProfileUpdateSerializer, PasswordChangeSerializer
from .models import CustomUser
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly, AllowAny

class SignUpView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):

        serializer = SignUpSerializer(data=request.data)

        if serializer.is_valid():
            user_data = serializer.validated_data 
            user_data.pop('confirm_password')  
            
            user = CustomUser.objects.create_user(
                **user_data
            )

            return Response({
                'msg': 'Signup muvaffaqiyatli',
                'status': status.HTTP_201_CREATED,
                'data': SignUpSerializer(user).data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
        
class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        
        if not user:
            raise ValidationError({
                'msg': 'username yoki parol xato',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        #a, b = 3, 6
        
        token, _ = Token.objects.get_or_create(user=user)
        
        return Response({
                'msg': 'login muvaffaqiyatli',
                'status': status.HTTP_200_OK,
                'token': str(token.key)
            })

class ProfileView(APIView):

    def get(self, request):
        serializer = ProfileSerializer(request.user)
        return Response({
            'msg': 'Profile',
            'status': status.HTTP_200_OK,
            'user': serializer.data
        })
        
class ProfileUpdateView(APIView):
    def patch(self, request):
        user = request.user
        serializer = ProfileUpdateSerializer(instance=user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'msg': 'Profile updated',
            'user': serializer.data
        })
        
        
class PasswordChangeView(APIView):
    def patch(self, request):
        serializer = PasswordChangeSerializer(instance=request.user, data=request.data, partial=True)
        if serializer.is_valid():
            old_password = serializer.validated_data['old_password']
            user = authenticate(username=request.user.username, password=old_password)
            if not user:
                raise ValidationError(
                "Eski parol xato"
            )
                
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            return Response({
            'msg': 'Password changed',
            'status': status.HTTP_200_OK
            })
            
        return Response(serializer.errors)


class LogoutView(APIView):
    def post(self, request):
        user = request.user
        token = Token.objects.get(user=user)
        token.delete()
        return Response({
            'msg': 'logout',
            'status': status.HTTP_200_OK
            })