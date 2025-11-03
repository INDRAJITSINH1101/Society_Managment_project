from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    SocietyListCreateView, UserRegisterView, UserListCreateView, 
    BlockWingListCreateView, FlatListCreateView,
    SocietyRetrieveUpdateDestroyView, UserRetrieveUpdateDestroyView,
    BlockWingRetrieveUpdateDestroyView, FlatRetrieveUpdateDestroyView 
)
from .serializers import CustomTokenObtainPairSerializer

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view(serializer_class=CustomTokenObtainPairSerializer), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/', UserRegisterView.as_view(), name='user-register'),

    path('societies/', SocietyListCreateView.as_view(), name='society-list-create'),
    path('societies/<int:pk>/', SocietyRetrieveUpdateDestroyView.as_view(), name='society-detail'),

    path('blocks/', BlockWingListCreateView.as_view(), name='block-wing-list-create'),
    path('blocks/<int:pk>/', BlockWingRetrieveUpdateDestroyView.as_view(), name='block-wing-detail'),
    
    path('flats/', FlatListCreateView.as_view(), name='flat-list-create'),
    path('flats/<int:pk>/', FlatRetrieveUpdateDestroyView.as_view(), name='flat-detail'),

    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserRetrieveUpdateDestroyView.as_view(), name='user-detail'),
]
