from .repositories import UserRepository
from rest_framework_simplejwt.tokens import RefreshToken

class UserService:
    @staticmethod
    def register_user(username, email, password):
        user = UserRepository.create_user(username=username, email=email, password=password)
        refresh = RefreshToken.for_user(user)
        return {
            'user': user,
            'refresh': str(refresh),
            'access': str(refresh.access_token)
        }
    
    @staticmethod
    def get_profile(user):
        return {
            'id': user.id,
            'username': user.username,
            'email': user.email
        }