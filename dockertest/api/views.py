from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    
    # Add a custom action to demonstrate extending functionality
    @action(detail=False)
    def recent(self, request):
        recent_items = Item.objects.order_by('-created_at')[:5]
        serializer = self.get_serializer(recent_items, many=True)
        return Response(serializer.data)
