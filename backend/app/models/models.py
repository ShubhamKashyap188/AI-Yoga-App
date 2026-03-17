"""MongoDB data models."""
from datetime import datetime
from typing import Optional, List


class User:
    """User model for MongoDB."""
    def __init__(
        self,
        email: str,
        full_name: str,
        hashed_password: str,
        age: Optional[int] = None,
        fitness_level: Optional[str] = None,
        fitness_goal: Optional[str] = None,
        injuries: Optional[List[str]] = None,
        preferences: Optional[dict] = None,
    ):
        self.email = email
        self.full_name = full_name
        self.hashed_password = hashed_password
        self.age = age
        self.fitness_level = fitness_level
        self.fitness_goal = fitness_goal
        self.injuries = injuries or []
        self.preferences = preferences or {}
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.is_active = True

    def to_dict(self):
        return {
            "email": self.email,
            "full_name": self.full_name,
            "hashed_password": self.hashed_password,
            "age": self.age,
            "fitness_level": self.fitness_level,
            "fitness_goal": self.fitness_goal,
            "injuries": self.injuries,
            "preferences": self.preferences,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "is_active": self.is_active,
        }


class YogaPose:
    """Yoga pose model for MongoDB."""
    def __init__(
        self,
        name: str,
        description: str,
        difficulty_level: str,
        benefits: List[str],
        precautions: List[str],
        duration_seconds: int,
        instructions: List[dict],
        sanskrit_name: Optional[str] = None,
        image_url: Optional[str] = None,
        contraindications: Optional[List[str]] = None,
        chakra: Optional[str] = None,
        muscle_groups: Optional[List[str]] = None,
    ):
        self.name = name
        self.sanskrit_name = sanskrit_name
        self.description = description
        self.image_url = image_url
        self.difficulty_level = difficulty_level
        self.benefits = benefits
        self.precautions = precautions
        self.contraindications = contraindications or []
        self.duration_seconds = duration_seconds
        self.instructions = instructions
        self.chakra = chakra
        self.muscle_groups = muscle_groups or []
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            "name": self.name,
            "sanskrit_name": self.sanskrit_name,
            "description": self.description,
            "image_url": self.image_url,
            "difficulty_level": self.difficulty_level,
            "benefits": self.benefits,
            "precautions": self.precautions,
            "contraindications": self.contraindications,
            "duration_seconds": self.duration_seconds,
            "instructions": self.instructions,
            "chakra": self.chakra,
            "muscle_groups": self.muscle_groups,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class YogaProgram:
    """Yoga program model for MongoDB."""
    def __init__(
        self,
        name: str,
        description: str,
        difficulty_level: str,
        category: str,
        duration_days: int,
        sessions_per_week: int,
        total_sessions: int,
        poses: List[str],
        benefits: List[str],
        image_url: Optional[str] = None,
        price: float = 0.0,
        instructor_id: Optional[str] = None,
    ):
        self.name = name
        self.description = description
        self.difficulty_level = difficulty_level
        self.category = category
        self.duration_days = duration_days
        self.sessions_per_week = sessions_per_week
        self.total_sessions = total_sessions
        self.image_url = image_url
        self.poses = poses
        self.benefits = benefits
        self.price = price
        self.instructor_id = instructor_id
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "difficulty_level": self.difficulty_level,
            "category": self.category,
            "duration_days": self.duration_days,
            "sessions_per_week": self.sessions_per_week,
            "total_sessions": self.total_sessions,
            "image_url": self.image_url,
            "poses": self.poses,
            "benefits": self.benefits,
            "price": self.price,
            "instructor_id": self.instructor_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class ClassBooking:
    """Class booking model for MongoDB."""
    def __init__(
        self,
        user_id: str,
        instructor_id: str,
        class_type: str,
        scheduled_time: datetime,
        duration_minutes: int = 60,
        notes: Optional[str] = None,
    ):
        self.user_id = user_id
        self.instructor_id = instructor_id
        self.class_type = class_type
        self.scheduled_time = scheduled_time
        self.duration_minutes = duration_minutes
        self.status = "scheduled"
        self.notes = notes
        self.cancellation_reason = None
        self.cancelled_at = None
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "instructor_id": self.instructor_id,
            "class_type": self.class_type,
            "scheduled_time": self.scheduled_time,
            "duration_minutes": self.duration_minutes,
            "status": self.status,
            "notes": self.notes,
            "cancellation_reason": self.cancellation_reason,
            "cancelled_at": self.cancelled_at,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class Instructor:
    """Instructor model for MongoDB."""
    def __init__(
        self,
        name: str,
        email: str,
        bio: str,
        specializations: List[str],
        experience_years: int,
        hourly_rate: float,
        image_url: Optional[str] = None,
    ):
        self.name = name
        self.email = email
        self.bio = bio
        self.specializations = specializations
        self.experience_years = experience_years
        self.image_url = image_url
        self.hourly_rate = hourly_rate
        self.rating = 5.0
        self.total_sessions = 0
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "bio": self.bio,
            "specializations": self.specializations,
            "experience_years": self.experience_years,
            "image_url": self.image_url,
            "hourly_rate": self.hourly_rate,
            "rating": self.rating,
            "total_sessions": self.total_sessions,
            "created_at": self.created_at,
        }
