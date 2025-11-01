from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import SocietyListCreateView,UserRegisterView,UserListCreateView,BlockWingListCreateView,FlatListCreateView

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/', UserRegisterView.as_view(), name='user-register'),

    path('societies/', SocietyListCreateView.as_view(), name='society-list-create'),

    path('blocks/', BlockWingListCreateView.as_view(), name='block-wing-list-create'),
    path('flats/', FlatListCreateView.as_view(), name='flat-list-create'),

    path('users/', UserListCreateView.as_view(), name='user-list-create'),
]
