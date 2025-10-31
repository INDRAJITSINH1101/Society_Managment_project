from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Society
from .serializers import SocirtySerializer
from .permissions import IsAdmin
from .utils import CustomResponse

# Create your views here.

class SocietyListCreateView(APIView):
  permission_classes = [IsAdmin]

  def get(self,request, *args, **kwargs):
    society = Society.objects.all()
    serializer = SocirtySerializer(society, many=True)
    return CustomResponse.success(
      message="Successfully retrived society list...",
      data=serializer.data
    )
  
  def post(self, request, *args, **kwargs):
    serializer = SocirtySerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return CustomResponse.success(
        message="Society Created Successfully...",
        data = serializer.data,
        http_status=status.HTTP_201_CREATED
      )
    
    return CustomResponse.error(
      message="Validation Failed...",
      data=serializer.data,
      http_status=status.HTTP_400_BAD_REQUEST
    )

