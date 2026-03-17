"""User schemas for request/response validation."""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserRegisterRequest(BaseModel):
    """User registration request schema."""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=8, description="User password (min 8 characters)")
    full_name: str = Field(..., min_length=2, description="User full name")
    age: Optional[int] = Field(None, ge=13, le=120, description="User age")


class UserLoginRequest(BaseModel):
    """User login request schema."""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., description="User password")


class UserProfile(BaseModel):
    """User profile schema."""
    id: str = Field(..., alias="_id")
    email: str
    full_name: str
    age: Optional[int] = None
    fitness_level: Optional[str] = Field(None, description="beginner, intermediate, advanced")
    fitness_goal: Optional[str] = None
    injuries: Optional[list[str]] = None
    preferences: Optional[dict] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserProfileUpdate(BaseModel):
    """User profile update schema."""
    full_name: Optional[str] = None
    age: Optional[int] = None
    fitness_level: Optional[str] = None
    fitness_goal: Optional[str] = None
    injuries: Optional[list[str]] = None
    preferences: Optional[dict] = None


class TokenResponse(BaseModel):
    """Authentication token response schema."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserProfile


class TokenRefreshRequest(BaseModel):
    """Token refresh request schema."""
    refresh_token: str


class ChangePasswordRequest(BaseModel):
    """Change password request schema."""
    old_password: str
    new_password: str = Field(..., min_length=8)
