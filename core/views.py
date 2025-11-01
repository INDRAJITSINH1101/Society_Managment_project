from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Society,MEMBER,User,ADMIN,SUBADMIN,STAFF,BlockWing,Flat
from .serializers import SocirtySerializer,UserCreateSerializer,UserSerializer,BlockWingSerializer,FlatSerializer
from .permissions import IsAdmin,IsAdminOrSubadmin
from .utils import CustomResponse
from rest_framework.permissions import AllowAny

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
      data=serializer.errors,
      http_status=status.HTTP_400_BAD_REQUEST
    )

class UserRegisterView(APIView):
  permission_classes = [AllowAny]

  def post(self, request, *args, **kwargs):
    data=request.data.copy()
    if 'role' not in data:
      data['role'] = MEMBER

    serializer = UserCreateSerializer(data=data)
    if serializer.is_valid():
      serializer.save()
      return CustomResponse.success(
        message="Register Successfully...",
        data = UserSerializer(serializer.instance).data,
        http_status=status.HTTP_201_CREATED
      )
    return CustomResponse.error(
      message= "Registration Failed...",
      data =  serializer.errors,
      http_status=status.HTTP_400_BAD_REQUEST
    )
  
class UserListCreateView(APIView):
  permission_classes = [IsAdmin]

  def get(self, request, *args, **kwargs):
    role_filter = request.query_params.get('role', None)
        
    users = User.objects.all()
        
    if role_filter is not None:
        try:
            role_filter = int(role_filter)
            valid_roles = [ADMIN, SUBADMIN, MEMBER, STAFF] 
            
            if role_filter in valid_roles:
                 users = users.filter(role=role_filter)
            else:
                 return CustomResponse.error(
                    message="Invalid role value provided for filtering. Use 1, 2, 3, or 4.",
                    http_status=status.HTTP_400_BAD_REQUEST
                 )
                 
        except ValueError:
             return CustomResponse.error(
                message="Role filter must (1=Admin, 2=Subadmin, 3=Member, 4=Staff).",
                  http_status=status.HTTP_400_BAD_REQUEST
            )
        
    serializer = UserSerializer(users, many=True)
        
    message = "Successfully retrieved user list..."
    if role_filter == ADMIN:
        message = "Successfully retrieved Admin list."
    elif role_filter == SUBADMIN:
        message = "Successfully retrieved Subadmin list."
    elif role_filter == MEMBER:
        message = "Successfully retrieved Society Member list."
    elif role_filter == STAFF:
        message = "Successfully retrieved Staff list."
        
    return CustomResponse.success(
        message=message,
        data=serializer.data
    )
  
  def post(self, request, *args, **kwargs):
    serializer = UserCreateSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return CustomResponse.success(
        message= "User Created Successfully...",
        data = UserSerializer(serializer.instance).data,
        http_status=status.HTTP_201_CREATED
      )
    
    return CustomResponse.error(
      message="Validation Failed...",
      data=serializer.errors,
      http_status=status.HTTP_400_BAD_REQUEST
    )
  
class BlockWingListCreateView(APIView):
   permission_classes = [IsAdminOrSubadmin]

   def get(self, request, *args, **kwargs):
      blocks = BlockWing.objects.all()
      society_id = request.query_params.get('society_id')

      if society_id:
         blocks = blocks.filter(society_id=society_id)

      serializer = BlockWingSerializer(blocks, many=True)

      return CustomResponse.success(
         message="Successfully retrieved Block/Wing list...",
         data=serializer.data
      )
   
   def post(self, request, *args, **kwargs):
      serializer = BlockWingSerializer(data=request.data)
      if serializer.is_valid():
         serializer.save()
         return CustomResponse.success(
            message="Block/Wing Created Successfully...",
            data=serializer.data,
            http_status=status.HTTP_201_CREATED
         )
      return CustomResponse.error(
        message="Validation Failed...",
        data=serializer.errors,
        http_status=status.HTTP_400_BAD_REQUEST
      )
   
class FlatListCreateView(APIView):
    permission_classes = [IsAdminOrSubadmin]

    def get(self, request, *args, **kwargs):
        flats = Flat.objects.all()
        block_wing_id = request.query_params.get('block_wing_id')
        
        if block_wing_id:
            flats = flats.filter(block_wing_id=block_wing_id)
            
        serializer = FlatSerializer(flats, many=True)
        return CustomResponse.success(
            message="Successfully retrieved Flat list...",
            data=serializer.data
        )

    def post(self, request, *args, **kwargs):
        serializer = FlatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return CustomResponse.success(
                message="Flat Created Successfully...",
                data=serializer.data,
                http_status=status.HTTP_201_CREATED
            )
        return CustomResponse.error(
            message="Validation Failed...",
            data=serializer.errors,
            http_status=status.HTTP_400_BAD_REQUEST
        )