from django.shortcuts import render
from rest_framework.permissions import IsAdminUser,IsAuthenticated
from .serializers import UserSerializer,TaskSerializer
from .models import User,Task
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.response import Response

class TaskCreateView(ListCreateAPIView):

    queryset = Task.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):

        task = Task.objects.all()

class TaskDetailsView(RetrieveUpdateDestroyAPIView):

    queryset = Task.objects.all()
    authentication_classes = [JWTAuthentication]

    def get_permissions(self,request):

       if self.request.method in ['PUT','PATCH','DELETE']:

           permission = [IsAdminUser]

       else :

           permission = [IsAuthenticated]

        return  [permission() for permission in permission]
    
class UserCreateView(ListCreateAPIView):

    queryset = User.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):

        user = User.objects.all()

class UserDetailsView(RetrieveUpdateDestroyAPIView):

    queryset = User.objects.all()
    authentication_classes = [JWTAuthentication]

    def get_permissions(self,request):

       if self.request.method in ['PUT','PATCH','DELETE']:

           permission = [IsAdminUser]

       else :

           permission = [IsAuthenticated]

        return  [permission() for permission in permission]

        
        
