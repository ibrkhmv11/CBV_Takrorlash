# from rest_framework.viewsets import ModelViewSet
from rest_framework import status , viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Book
from .serializers import BookSerializer


# class BookViewSet(ModelViewSet):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookViewSet(viewsets.ViewSet):

  def list(self, request):
    queryset = Book.objects.all()
    serializer = BookSerializer(queryset, many=True)
    return Response(serializer.data)

  def create(self, request):
    serializer = BookSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)

  def retrieve(self, request, pk=None):
    queryset = Book.objects.all()
    book = get_object_or_404(queryset, pk=pk)
    serializer = BookSerializer(book)
    return Response(serializer.data)

  def update(self, request, pk=None):
    queryset = Book.objects.all()
    book = get_object_or_404(queryset, pk=pk)
    serializer = BookSerializer(book, data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)

  def partial_update(self, request, pk=None):
    queryset = Book.objects.all()
    book = get_object_or_404(queryset, pk=pk)
    serializer = BookSerializer(book, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)

  def destroy(self, request, pk=None):
    queryset = Book.objects.all()
    book = get_object_or_404(queryset, pk=pk)
    book.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)