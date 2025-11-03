from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import User,Society,BlockWing,Flat
from rest_framework.exceptions import AuthenticationFailed

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        if not user.is_approved: # <--- Naya Code
            raise AuthenticationFailed(
                {'detail': "Aapka account abhi Admin/Subadmin se approval ka intezaar kar raha hai. Approval ke baad hi login kar sakte hain."},
                code='approval_pending'
            )
        token = super().get_token(user)

        token['role'] = user.role
        token['is_staff'] = user.is_staff

        return token

class SocirtySerializer(serializers.ModelSerializer):
  class Meta:
    model = Society
    fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ('id', 'username', 'email', 'role','is_approved','mobile_number','address','permanent_address')
    read_only_fields = ('role',)

class UserCreateSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ('username', 'email', 'password', 'role','mobile_number','address','permanent_address')
    extra_kwargs = {'password': {'write_only': True}}

  def create(self, validated_data):
    user = User.objects.create_user(**validated_data)
    return user
  
class BlockWingSerializer(serializers.ModelSerializer):
  society_name = serializers.ReadOnlyField(source='society.name')
  class Meta:
    model = BlockWing
    fields = ['id', 'society', 'society_name', 'name']
    read_only_field = ['society_name']

class FlatSerializer(serializers.ModelSerializer):
  block_wing_name = serializers.ReadOnlyField(source='block_wing.name')
  owner = serializers.SlugRelatedField(
    queryset=User.objects.all(), 
    slug_field='username',       
    required=False,              
    allow_null=True              
  )
  class Meta:
    model = Flat
    fields = ['id', 'block_wing', 'block_wing_name', 'flat_number', 'owner']
    read_only_fields = ['block_wing_name', 'owner_username']