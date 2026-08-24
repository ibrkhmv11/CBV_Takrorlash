from .models import Book
from .serializers import BookSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

class BookListCreate(APIView):
    def get(self , request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response({"books":serializer.data} , status=status.HTTP_200_OK)

    def post(self , request):
        serializer = BookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'book' : serializer.data}, status=status.HTTP_201_CREATED)

class BookDetailDeleteUpdate(APIView):
    def get(self,request,pk):
        book = get_object_or_404(Book,pk=pk)
        serializer = BookSerializer(book)
        return Response(serializer.data)

    def put(self,request,pk):
        book = get_object_or_404(Book,pk=pk)
        serializer = BookSerializer(instance=book, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'book' : serializer.data}, status=status.HTTP_200_OK)

    def delete(self,request,pk):
        book = get_object_or_404(Book,pk=pk)
        book.delete()
        return Response({'msg' : "Kitob o'chirildi  "} , status=status.HTTP_204_NO_CONTENT)

    def patch(self,request,pk):
        book = get_object_or_404(Book,pk=pk)
        serializer = BookSerializer(instance=book, data=request.data , partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'book' : serializer.data}, status=status.HTTP_200_OK)