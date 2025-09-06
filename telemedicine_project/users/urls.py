from django.urls import path
from .views import UserCreateView, UserProfileView

urlpatterns = [
    path('users/register/', UserCreateView.as_view(), name='user-register'),
    path('users/me/', UserProfileView.as_view(), name='user-profile'),
]

