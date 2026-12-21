from rest_framework import viewsets

from .models import Book
from .serializers import BookSerializer
from .permissions import IsAuthenticatedUser


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("id")
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedUser]
