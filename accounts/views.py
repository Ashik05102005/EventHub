from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import RegisterSerializer , UserProfileSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User

# Create your views here.
class RegisterAPIView(APIView):
    authentication_classes = []
    def post(self , request):
        data = request.data 
        serializer = RegisterSerializer(data = data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data , status=status.HTTP_201_CREATED)
        

class ViewProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self , request):
        serializer = UserProfileSerializer( instance = request.user)
        return Response(serializer.data)