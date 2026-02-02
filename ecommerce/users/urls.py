# users/urls.py
from django.urls import path
from .views import RegisterAPIView, LoginAPIView, UserListView

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('all/', UserListView.as_view(), name='user-list'),
]
