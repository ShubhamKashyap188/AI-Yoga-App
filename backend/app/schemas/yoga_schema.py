"""Yoga-related schemas for request/response validation."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class PoseInstruction(BaseModel):
    """Pose instruction schema."""
    step: int
    description: str
    duration_seconds: Optional[int] = None


class YogaPose(BaseModel):
    """Yoga pose schema."""
    id: str = Field(..., alias="_id")
    name: str
    sanskrit_name: Optional[str] = None
    description: str
    image_url: Optional[str] = None
    difficulty_level: str = Field(..., description="beginner, intermediate, advanced")
    benefits: List[str]
    precautions: List[str]
    contraindications: List[str] = []
    duration_seconds: int
    instructions: List[PoseInstruction]
    chakra: Optional[str] = None
    muscle_groups: List[str] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PoseCreate(BaseModel):
    """Yoga pose creation schema."""
    name: str
    sanskrit_name: Optional[str] = None
    description: str
    image_url: Optional[str] = None
    difficulty_level: str
    benefits: List[str]
    precautions: List[str]
    contraindications: Optional[List[str]] = []
    duration_seconds: int
    instructions: List[PoseInstruction]
    chakra: Optional[str] = None
    muscle_groups: Optional[List[str]] = []


class YogaProgram(BaseModel):
    """Yoga program schema."""
    id: str = Field(..., alias="_id")
    name: str
    description: str
    difficulty_level: str
    category: str
    duration_days: int
    sessions_per_week: int
    total_sessions: int
    image_url: Optional[str] = None
    poses: List[str]  # Pose IDs
    benefits: List[str]
    price: float = 0.0
    instructor_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProgramCreate(BaseModel):
    """Yoga program creation schema."""
    name: str
    description: str
    difficulty_level: str
    category: str
    duration_days: int
    sessions_per_week: int
    total_sessions: int
    image_url: Optional[str] = None
    poses: List[str]
    benefits: List[str]
    price: float = 0.0
    instructor_id: Optional[str] = None


class YogaSession(BaseModel):
    """Yoga session schema."""
    id: str = Field(..., alias="_id")
    user_id: str
    program_id: str
    session_number: int
    poses: List[str]  # Pose IDs
    duration_minutes: int
    completed: bool = False
    completed_at: Optional[datetime] = None
    notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SessionCreate(BaseModel):
    """Yoga session creation schema."""
    program_id: str
    session_number: int
    poses: List[str]
    duration_minutes: int
    notes: Optional[str] = None


class AIYogaPlanRequest(BaseModel):
    """AI yoga plan generation request."""
    age: int = Field(..., ge=13, le=120)
    fitness_goal: str = Field(..., description="weight_loss, flexibility, strength, stress_relief, etc.")
    experience_level: str = Field(..., description="beginner, intermediate, advanced")
    injuries: List[str] = Field(default=[], description="List of injuries or limitations")
    duration_weeks: int = Field(default=4, ge=1, le=12)
    sessions_per_week: int = Field(default=3, ge=1, le=7)


class AIYogaPlan(BaseModel):
    """AI generated yoga plan schema."""
    goal: str
    experience_level: str
    duration_weeks: int
    sessions_per_week: int
    weekly_schedule: List[dict]
    safety_tips: List[str]
    progress_tips: List[str]
    modifications: List[str]
    estimated_results: str
