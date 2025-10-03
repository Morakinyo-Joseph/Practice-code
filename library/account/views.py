from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterUserSerializer


class RegisterUserView(APIView):
    """
    Handles registering a user.
    """
    def post(self, request):
        serializer = RegisterUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save() 

            return Response({
                "message": "success",
                "data": serializer.data
            })
        
        return Response({
            "message": "failed",
            "info": serializer.errors
        })