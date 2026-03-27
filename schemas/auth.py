from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    username: str  
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    username: str
    is_admin: bool