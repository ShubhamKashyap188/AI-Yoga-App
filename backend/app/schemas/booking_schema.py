"""Booking schemas for request/response validation."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class InstructorProfile(BaseModel):
    """Instructor profile schema."""
    id: str = Field(..., alias="_id")
    name: str
    email: str
    bio: str
    specializations: list[str]
    experience_years: int
    image_url: Optional[str] = None
    hourly_rate: float
    rating: float = 5.0
    total_sessions: int = 0
    created_at: datetime

    class Config:
        from_attributes = True


class InstructorCreate(BaseModel):
    """Instructor creation schema."""
    name: str
    email: str
    bio: str
    specializations: list[str]
    experience_years: int
    image_url: Optional[str] = None
    hourly_rate: float


class ClassBooking(BaseModel):
    """Class booking schema."""
    id: str = Field(..., alias="_id")
    user_id: str
    instructor_id: str
    class_type: str
    scheduled_time: datetime
    duration_minutes: int
    status: str = Field(..., description="scheduled, completed, cancelled")
    notes: Optional[str] = None
    cancellation_reason: Optional[str] = None
    cancelled_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class BookingCreate(BaseModel):
    """Class booking creation schema."""
    instructor_id: str
    class_type: str
    scheduled_time: datetime
    duration_minutes: int = 60
    notes: Optional[str] = None


class BookingUpdate(BaseModel):
    """Class booking update schema."""
    scheduled_time: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    notes: Optional[str] = None
    status: Optional[str] = None


class BookingCancel(BaseModel):
    """Class booking cancellation schema."""
    reason: str


class AvailabilitySlot(BaseModel):
    """Instructor availability slot."""
    date: str  # YYYY-MM-DD
    start_time: str  # HH:MM
    end_time: str  # HH:MM
    available: bool = True
