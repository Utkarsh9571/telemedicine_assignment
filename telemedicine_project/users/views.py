from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import NewUser
from .serializers import UserSerializer

class UserCreateView(generics.CreateAPIView):
    queryset = NewUser.objects.all()
    serializer_class = UserSerializer

class UserProfileView(generics.RetrieveUpdateDestroyAPIView):
    queryset = NewUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        # This will ensure a user can only retrieve, update or delete their own profile
        return self.request.user
