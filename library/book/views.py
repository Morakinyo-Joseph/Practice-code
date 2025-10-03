from django.shortcuts import render
from .serializers import BookSerializer, BookFilterSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User


from .models import Book


class CreateBookView(APIView):
    """
    Handle's book creation
    """
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "success",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "message": "failed",
            "info": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    

class RetrieveBookView(APIView):
    """
    Handles retrieving the book instance(s)
    """
    def get(self, request):
        filter_serializer = BookFilterSerializer(data=request.query_params)
        if filter_serializer.is_valid():
            filters = filter_serializer.data

            queryset = Book.objects.filter(active=True)

            if filters.get("book_id"):
                queryset = queryset.filter(id=filters["book_id"])

            if filters.get("title"):
                queryset = queryset.filter(title=filters["title"])
            
            if filters.get("user"):
                queryset = queryset.filter(borrowed_by=filters["user"])

            serializer = BookSerializer(instance=queryset, many=True)
            return Response({
                "message": "success",
                "data": serializer.data
            })
        

class BorrowBookView(APIView):
    def post(self, request, book_id):
        user = request.data.get("user")
        user = User.objects.get(id=user)
        book = Book.objects.get(id=book_id)
        context = {
            "user": user
        }
   
        # if serializer.is_valid():
        #     serializer.save()
        from .service import borrow_book
        borrow = borrow_book(book, user)
        serializer = BookSerializer(
            instance=book_id, 
        )
        return Response({
            "message": "success",
            "data": serializer.data
        })
        
        # return Response({
        #     "message": "failed",
        #     "data": serializer.errors
        # })

