from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from repository.user_repository import UserRepository
from services.user_service import UserService
from schemas.auth import LoginRequest, LoginResponse
from schemas.user import UserCreate, UserResponse
from utils.security import verify_password
from utils.auth import create_access_token, get_current_user_from_token
import datetime

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=LoginResponse)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):

    repo = UserRepository(db)

    user = None
    if "@" in login_data.username:
        user = repo.get_user_by_email(login_data.username)
    else:
        user = repo.get_by_username(login_data.username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = datetime.timedelta(minutes=60)
    access_token = create_access_token(
        data={
            "user_id": user.id,
            "username": user.username,
            "is_admin": user.is_admin,
            "email": user.email
        },
        expires_delta=access_token_expires
    )

    return LoginResponse(
        access_token=access_token,
        user_id=user.id,
        username=user.username,
        is_admin=user.is_admin
    )


@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):

    repo = UserRepository(db)
    service = UserService(repo)

    if repo.get_by_username(user.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )

    if repo.get_user_by_email(user.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    new_user = service.create_user(user)
    return new_user