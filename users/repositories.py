from .models import User

class UserRepository:
    @staticmethod
    def create_user(**kwargs):
        user = User.objects.create_user(**kwargs)
        return user

    @staticmethod
    def get_user_by_email(email):
        return User.objects.filter(email=email).first()