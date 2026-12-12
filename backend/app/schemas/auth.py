from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr
from app.models.user import RoleEnum

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    user_id: int
    full_name: str
    email: str
    business_id: Optional[int] = None

class TokenPayload(BaseModel):
    sub: Optional[str] = None
    role: Optional[str] = None
    user_id: Optional[int] = None

class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    phone: Optional[str] = None
    role: RoleEnum = RoleEnum.ENTREPRENEUR
    
    # Optional entrepreneur profile fields
    village: Optional[str] = "Thanjavur"
    district: Optional[str] = "Thanjavur"
    state: Optional[str] = "Tamil Nadu"
    category: Optional[str] = "Agriculture"
    business_name: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    phone: Optional[str] = None
    role: RoleEnum
    is_active: bool
    is_verified: bool
    preferred_language: str
    created_at: datetime
    business_id: Optional[int] = None
    business_name: Optional[str] = None

    class Config:
        from_attributes = True
