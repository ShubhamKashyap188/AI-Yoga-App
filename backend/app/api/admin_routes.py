"""Admin API routes for yoga SaaS management and analytics."""

from datetime import datetime
from typing import Any

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.api.dependencies import get_current_user_id
from app.schemas.booking_schema import InstructorCreate
from app.schemas.yoga_schema import ProgramCreate
from app.services.booking_service import BookingService
from app.services.yoga_service import YogaService

router = APIRouter(prefix="/api/admin", tags=["Admin"])

booking_service = BookingService()
yoga_service = YogaService()


def _serialize(value: Any):
    if isinstance(value, ObjectId):
        return str(value)
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, list):
        return [_serialize(item) for item in value]
    if isinstance(value, dict):
        return {key: _serialize(item) for key, item in value.items()}
    return value


@router.get("/analytics")
async def get_admin_analytics(current_user_id: str = Depends(get_current_user_id)):
    """Return high-level platform analytics for admin dashboard."""
    try:
        booking_service._ensure_collections()
        db = booking_service.db
        if db is None:
            raise RuntimeError("Database not initialized")

        users_collection = db.get_collection("users")
        poses_collection = db.get_collection("yoga_poses")
        programs_collection = db.get_collection("yoga_programs")

        total_users = await users_collection.count_documents({})
        total_poses = await poses_collection.count_documents({})
        total_programs = await programs_collection.count_documents({})
        total_instructors = await booking_service.instructors_collection.count_documents({})
        total_bookings = await booking_service.bookings_collection.count_documents({})

        upcoming_bookings = await booking_service.bookings_collection.count_documents(
            {"scheduled_time": {"$gte": datetime.utcnow()}, "status": {"$ne": "cancelled"}}
        )
        completed_bookings = await booking_service.bookings_collection.count_documents(
            {"status": "completed"}
        )

        return {
            "total_users": total_users,
            "total_poses": total_poses,
            "total_programs": total_programs,
            "total_instructors": total_instructors,
            "total_bookings": total_bookings,
            "upcoming_bookings": upcoming_bookings,
            "completed_bookings": completed_bookings,
        }
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch analytics: {exc}",
        )


@router.get("/programs")
async def get_admin_programs(
    limit: int = Query(50, ge=1, le=200),
    current_user_id: str = Depends(get_current_user_id),
):
    """Get programs for admin management."""
    programs = await yoga_service.get_all_programs(limit=limit)
    return _serialize(programs)


@router.post("/programs")
async def create_admin_program(
    payload: ProgramCreate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Create yoga program as admin."""
    try:
        program_id = await yoga_service.create_program(payload)
        return {"id": program_id, "message": "Program created successfully"}
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create program: {exc}",
        )


@router.put("/programs/{program_id}")
async def update_admin_program(
    program_id: str,
    payload: ProgramCreate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Update yoga program as admin."""
    try:
        success = await yoga_service.update_program(program_id, payload.model_dump())
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Program not found or no changes detected",
            )
        return {"message": "Program updated successfully"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update program: {exc}",
        )


@router.get("/instructors")
async def get_admin_instructors(
    limit: int = Query(50, ge=1, le=200),
    current_user_id: str = Depends(get_current_user_id),
):
    """Get instructors for admin management."""
    instructors = await booking_service.get_all_instructors(limit=limit)
    return _serialize(instructors)


@router.post("/instructors")
async def create_admin_instructor(
    payload: InstructorCreate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Create instructor as admin."""
    try:
        instructor_id = await booking_service.create_instructor(
            name=payload.name,
            email=payload.email,
            bio=payload.bio,
            specializations=payload.specializations,
            experience_years=payload.experience_years,
            hourly_rate=payload.hourly_rate,
            image_url=payload.image_url,
        )
        return {"id": instructor_id, "message": "Instructor created successfully"}
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create instructor: {exc}",
        )


@router.put("/instructors/{instructor_id}")
async def update_admin_instructor(
    instructor_id: str,
    payload: InstructorCreate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Update instructor as admin."""
    try:
        success = await booking_service.update_instructor(instructor_id, payload.model_dump())
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Instructor not found or no changes detected",
            )
        return {"message": "Instructor updated successfully"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update instructor: {exc}",
        )


@router.get("/bookings")
async def get_admin_bookings(
    limit: int = Query(200, ge=1, le=500),
    current_user_id: str = Depends(get_current_user_id),
):
    """Get bookings for admin management."""
    bookings = await booking_service.get_all_bookings(limit=limit)
    return _serialize(bookings)
