from django.shortcuts import render
from .models import Profile
from .serializers import ProfileSerializer
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

class UserRegistrationView(APIView):

    permission_classes = [AllowAny]

    def post (self,request):

        serializer = UserRegistrationView(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    'msg':'user registration successfully done'
                },
                status=status.HTTP_201_CREATED
            )
        
        return Response(
            serializer.errors,
            status=status.HTTP_404_BAD_REQUEST
        )