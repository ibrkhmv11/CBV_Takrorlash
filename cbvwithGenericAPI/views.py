from .models import Book
from .serializers import BookSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView

class BookListCreate(GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get(self , request):
        books = self.get_queryset().all()
        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)

    def post(self , request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class BookDetailDeleteUpdate(GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    lookup_field = 'pk'

    def delete(self , request,pk):
        book = self.get_object()
        book.delete()
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def put(self , request,pk):
        book = self.get_object()
        serializer = self.get_serializer(book, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self,request,pk):
        book = self.get_object()
        serializer = self.get_serializer(book, data=request.data , partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def get(self , request,pk):
        book = self.get_object()
        serializer = self.get_serializer(book)
        return Response(serializer.data)