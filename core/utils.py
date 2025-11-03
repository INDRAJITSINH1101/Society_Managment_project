from rest_framework.response import Response
from rest_framework import status

class CustomResponse:
  @staticmethod
  def success(message, data=None, http_status=status.HTTP_200_OK):
    return Response({
      "status":http_status,
      "message":message,
      "data":data if data is not None else []
    }, status=http_status)
  
  @staticmethod
  def error(message, data=None, http_status=status.HTTP_400_BAD_REQUEST):
    return Response({
      "status":http_status,
      "message":message,
      "data":data if data is not None else []
    }, status=http_status)