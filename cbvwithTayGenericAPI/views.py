from .models import Book
from .serializers import BookSerializer
from rest_framework.generics import ListCreateAPIView , RetrieveUpdateDestroyAPIView

class BookListCreateAPIView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
