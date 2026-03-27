from models.user import User
from repository.user_repository import UserRepository
from utils.security import hash_password

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, user_data):
        hashed = hash_password(user_data.password)
        return self.repo.create_user(
            username=user_data.username,
            email=user_data.email,
            password=hashed,
            is_admin=getattr(user_data, "is_admin", False)
        )
