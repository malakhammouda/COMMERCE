from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Shop
from .serializers import ShopSerializer

class ShopViewSet(viewsets.ModelViewSet):
    serializer_class = ShopSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



    def get_queryset(self):
        # Anyone can see all shops
        return Shop.objects.all()

    def perform_create(self, serializer):
        # Owner is the logged-in user
        serializer.save(owner=self.request.user)
