from sqlalchemy.orm import Session

from models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    def get_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def create_user(self, username: str, email: str, password: str, is_admin: bool = False):
        user = User(username=username, email=email, password=password, is_admin=is_admin)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user


    def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()