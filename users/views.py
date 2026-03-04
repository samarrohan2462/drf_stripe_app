from rest_framework import generics, permissions
from rest_framework.response import Response
from .serializers import UserRegisterSerializer, UserProfileSerializer
from .services import UserService

class RegisterView(generics.GenericAPIView):
    serializer_class = UserRegisterSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = UserService.register_user(**serializer.validated_data)
        return Response(data)

class ProfileView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        profile = UserService.get_profile(request.user)
        return Response(profile)