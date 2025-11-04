from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import (
   Society,MEMBER,
   User,ADMIN,SUBADMIN,
   STAFF,BlockWing,Flat
   )
from .serializers import (
  SocirtySerializer,UserCreateSerializer,
  UserSerializer,BlockWingSerializer,
  FlatSerializer
  )
from .permissions import (
   IsAdmin,IsAdminOrSubadmin,IsAdminOrOwner
   )
from .utils import CustomResponse
from rest_framework.permissions import AllowAny
from rest_framework.generics import get_object_or_404
from django.db.models import Q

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

  def delete(self, request, *args, **kwargs): 
      ids = request.data.get('ids', [])
      if not isinstance(ids, list) or not all(isinstance(i, (int, str)) for i in ids):
          return CustomResponse.error(
              message="Invalid data format. 'ids' must be a list of IDs.",
              http_status=status.HTTP_400_BAD_REQUEST
          )
      
      delete_count, _ = Society.objects.filter(id__in=ids).delete()
      
      if delete_count == 0:
           return CustomResponse.error(
                message="No Society found with the provided IDs.",
                http_status=status.HTTP_404_NOT_FOUND
            )

      return CustomResponse.success(
          message=f"{delete_count} Societies deleted successfully...",
          http_status=status.HTTP_204_NO_CONTENT
      )
  
class SocietyRetrieveUpdateDestroyView(APIView):
   permission_classes = [IsAdminOrOwner]

   def get_object(self,pk):
      return get_object_or_404(Society, pk=pk)
   
   def get(self, request, pk, *args, **kwargs):
      society = self.get_object(pk=pk)
      serializer = SocirtySerializer(society)
      return CustomResponse.success(
         message="Successfully retrived society details...",
         data=serializer.data
      )
   
   def put(self, request, pk, *args, **kwargs):
      society = self.get_object(pk)
      serializer = SocirtySerializer(society, data=request.data, partial=True)
      if serializer.is_valid():
         serializer.save()
         return CustomResponse.success(
            message="Society Updated Successfully...",
            data= serializer.data
         )
      return CustomResponse.error(
         message="Validation Failed...",
         data=serializer.errors
      )
   
   def delete(self, request, pk, *args, **kwargs):
      society = self.get_object(pk)
      society.delete()
      return CustomResponse.success(
         message="Society Deleted Successfully...",
         http_status=status.HTTP_204_NO_CONTENT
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
  
class UserRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAdminOrOwner] 

    def get_object(self, pk):
        return get_object_or_404(User, pk=pk)

    def get(self, request, pk, *args, **kwargs):
        user = self.get_object(pk=pk)
        self.check_object_permissions(request, user)
        data = request.data.copy()
        is_admin_or_subadmin = request.user and request.user.is_authenticated and request.user.role in [ADMIN, SUBADMIN]

        if 'is_approved' in data and not is_admin_or_subadmin:
           del data['is_approved']
        serializer = UserSerializer(user)
        return CustomResponse.success(
            message="Successfully retrieved user details...",
            data=serializer.data
        )

    def put(self, request, pk, *args, **kwargs):
        user = self.get_object(pk)
        self.check_object_permissions(request, user)
        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return CustomResponse.success(
               message="User Updated Successfully...", 
               data=serializer.data
            )
        return CustomResponse.error(
           message="Validation Failed...", 
           data=serializer.errors
        )

    def delete(self, request, pk, *args, **kwargs):
        user = self.get_object(pk)
        self.check_object_permissions(request, user)
        user.delete()
        return CustomResponse.success(
            message="User Deleted Successfully...",
            http_status=status.HTTP_204_NO_CONTENT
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
   
   def delete(self, request, *args, **kwargs):
      ids = request.data.get('ids', [])
      if not isinstance(ids, list) or not all(isinstance(i, (int,str))for i in ids):
         return CustomResponse.error(
            message="Invalid data format. 'ids' must be a list of IDs.",
            http_status=status.HTTP_400_BAD_REQUEST
         )
      
      delete_count, _ = BlockWing.objects.filter(id__in=ids).delete()

      if delete_count == 0:
         return CustomResponse.error(
                message="No Block/Wing found with the provided IDs.",
                http_status=status.HTTP_404_NOT_FOUND
            )
      
      return CustomResponse.success(
          message=f"{delete_count} Blocks/Wings deleted successfully...",
          http_status=status.HTTP_204_NO_CONTENT
      )
   
class BlockWingRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAdminOrSubadmin] 

    def get_object(self, pk):
        return get_object_or_404(BlockWing, pk=pk)
    
    def get(self, request, pk, *args, **kwargs):
        block = self.get_object(pk=pk)
        serializer = BlockWingSerializer(block)
        return CustomResponse.success(
           message="Successfully retrieved block/wing details...", 
           data=serializer.data
        )

    def put(self, request, pk, *args, **kwargs):
        block = self.get_object(pk)
        serializer = BlockWingSerializer(block, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return CustomResponse.success(
               message="Block/Wing Updated Successfully...", 
               data=serializer.data
            )
        return CustomResponse.error(
           message="Validation Failed...", 
           data=serializer.errors
        )
        
    def delete(self, request, pk, *args, **kwargs):
        block = self.get_object(pk)
        block.delete()
        return CustomResponse.success(
           message="Block/Wing Deleted Successfully...", 
           http_status=status.HTTP_204_NO_CONTENT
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
    
    def delete(self, request, *args, **kwargs):
      ids = request.data.get('ids', [])
      if not isinstance(ids, list) or not all(isinstance(i, (int, str)) for i in ids):
          return CustomResponse.error(
              message="Invalid data format. 'ids' must be a list of IDs.",
              http_status=status.HTTP_400_BAD_REQUEST
          )
      
      delete_count, _ = Flat.objects.filter(id__in=ids).delete()
      
      if delete_count == 0:
           return CustomResponse.error(
                message="No Flat found with the provided IDs.",
                http_status=status.HTTP_404_NOT_FOUND
            )

      return CustomResponse.success(
          message=f"{delete_count} Flats deleted successfully...",
          http_status=status.HTTP_204_NO_CONTENT
      )
    
class FlatRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAdminOrSubadmin] 

    def get_object(self, pk):
        return get_object_or_404(Flat, pk=pk)

    def get(self, request, pk, *args, **kwargs):
        flat = self.get_object(pk=pk)
        serializer = FlatSerializer(flat)
        return CustomResponse.success(
           message="Successfully retrieved flat details...", 
           data=serializer.data
        )

    def put(self, request, pk, *args, **kwargs):
        flat = self.get_object(pk)
        serializer = FlatSerializer(flat, data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return CustomResponse.success(
               message="Flat Updated Successfully...", 
               data=serializer.data
            )
        return CustomResponse.error(
           message="Validation Failed...", 
           data=serializer.errors
        )

    def delete(self, request, pk, *args, **kwargs):
        flat = self.get_object(pk)
        flat.delete()
        return CustomResponse.success(
           message="Flat Deleted Successfully...", 
           http_status=status.HTTP_204_NO_CONTENT
        )