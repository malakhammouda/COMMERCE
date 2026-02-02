# users/views.py
from django.contrib.auth import authenticate, login
from django.contrib.auth import get_user_model
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics

from .serializers import UserSerializer

User = get_user_model()


# -------------------------------
# API Views (POSTMAN READY)
# -------------------------------
@method_decorator(csrf_exempt, name='dispatch')
class RegisterAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        role = request.data.get("role")

        if not username or not password:
            return Response({"error": "Username and password required"},
                            status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"},
                            status=status.HTTP_400_BAD_REQUEST)

        User.objects.create_user(username=username, password=password, role=role)

        return Response({"message": "User registered successfully"},
                        status=status.HTTP_201_CREATED)


@method_decorator(csrf_exempt, name='dispatch')
class LoginAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)
        if not user:
            return Response({"error": "Invalid credentials"},
                            status=status.HTTP_401_UNAUTHORIZED)

        return Response({
            "message": "Login successful",
            "id": user.id,
            "username": user.username,
            "role": user.role
        }, status=status.HTTP_200_OK)


# -------------------------------
# DRF Generic Views
# -------------------------------
class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
