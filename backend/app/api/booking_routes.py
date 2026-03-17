"""Booking API routes."""
import logging
from typing import List
from fastapi import APIRouter, HTTPException, status, Depends, Query
from datetime import datetime
from app.schemas.booking_schema import (
    ClassBooking,
    BookingCreate,
    BookingUpdate,
    BookingCancel,
    InstructorProfile,
    InstructorCreate,
)
from app.services.booking_service import BookingService
from app.api.dependencies import get_current_user_id

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/bookings", tags=["Bookings"])
booking_service = BookingService()


# ========== Class Bookings ==========

@router.post("/create", response_model=dict)
async def create_booking(
    request: BookingCreate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Create a new class booking."""
    try:
        booking_id = await booking_service.create_booking(
            user_id=current_user_id,
            instructor_id=request.instructor_id,
            class_type=request.class_type,
            scheduled_time=request.scheduled_time,
            duration_minutes=request.duration_minutes,
            notes=request.notes,
        )

        return {
            "id": booking_id,
            "message": "Booking created successfully",
            "status": "scheduled",
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except RuntimeError as e:
        logger.error(f"Database unavailable during booking create: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error creating booking: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create booking",
        )


@router.get("/my-bookings", response_model=List[ClassBooking])
async def get_my_bookings(current_user_id: str = Depends(get_current_user_id)):
    """Get all bookings for current user."""
    try:
        bookings = await booking_service.get_user_bookings(current_user_id)
        return bookings
    except RuntimeError as e:
        logger.error(f"Database unavailable during my-bookings fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting user bookings: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get bookings",
        )


@router.get("/id/{booking_id}", response_model=ClassBooking)
async def get_booking(booking_id: str):
    """Get a specific booking."""
    try:
        booking = await booking_service.get_booking(booking_id)
        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found",
            )
        return booking
    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during booking fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting booking: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get booking",
        )


@router.put("/id/{booking_id}", response_model=dict)
async def update_booking(
    booking_id: str,
    request: BookingUpdate,
    current_user_id: str = Depends(get_current_user_id),
):
    """Update a booking."""
    try:
        booking = await booking_service.get_booking(booking_id)
        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found",
            )

        if booking["user_id"] != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this booking",
            )

        updates = request.dict(exclude_unset=True)
        success = await booking_service.update_booking(booking_id, updates)

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update booking",
            )

        return {"message": "Booking updated successfully"}

    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during booking update: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error updating booking: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update booking",
        )


@router.post("/id/{booking_id}/cancel", response_model=dict)
async def cancel_booking(
    booking_id: str,
    request: BookingCancel,
    current_user_id: str = Depends(get_current_user_id),
):
    """Cancel a booking."""
    try:
        booking = await booking_service.get_booking(booking_id)
        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found",
            )

        if booking["user_id"] != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to cancel this booking",
            )

        success = await booking_service.cancel_booking(booking_id, request.reason)

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to cancel booking",
            )

        return {"message": "Booking cancelled successfully"}

    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during booking cancel: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error cancelling booking: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to cancel booking",
        )


# ========== Instructors ==========

@router.get("/instructors/list", response_model=List[InstructorProfile])
async def get_instructors(limit: int = 20):
    """Get all instructors."""
    try:
        instructors = await booking_service.get_all_instructors(limit=limit)
        return instructors
    except RuntimeError as e:
        logger.error(f"Database unavailable during instructors fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting instructors: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get instructors",
        )


@router.get("/instructors/{instructor_id}", response_model=InstructorProfile)
async def get_instructor(instructor_id: str):
    """Get a specific instructor."""
    try:
        instructor = await booking_service.get_instructor(instructor_id)
        if not instructor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Instructor not found",
            )
        return instructor
    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during instructor fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting instructor: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get instructor",
        )


@router.get("/instructors/by-specialization/{specialization}")
async def get_instructors_by_specialization(specialization: str, limit: int = 20):
    """Get instructors by specialization."""
    try:
        instructors = await booking_service.get_instructors_by_specialization(
            specialization=specialization,
            limit=limit,
        )
        return instructors
    except RuntimeError as e:
        logger.error(f"Database unavailable during specialized instructors fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting instructors: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get instructors",
        )


@router.post("/instructors/create", response_model=dict)
async def create_instructor(request: InstructorCreate):
    """Create a new instructor (admin only)."""
    try:
        instructor_id = await booking_service.create_instructor(
            name=request.name,
            email=request.email,
            bio=request.bio,
            specializations=request.specializations,
            experience_years=request.experience_years,
            hourly_rate=request.hourly_rate,
            image_url=request.image_url,
        )

        return {"id": instructor_id, "message": "Instructor created successfully"}

    except Exception as e:
        logger.error(f"Error creating instructor: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create instructor",
        )


@router.get("/instructors/{instructor_id}/available-slots", response_model=List[str])
async def get_instructor_available_slots(
    instructor_id: str,
    date: str = Query(..., description="Date in YYYY-MM-DD format"),
):
    """Get available booking slots for an instructor on a specific date."""
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid date format. Use YYYY-MM-DD",
        )

    try:
        return await booking_service.get_available_slots(instructor_id=instructor_id, date=date)
    except RuntimeError as e:
        logger.error(f"Database unavailable during available slots fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error getting available slots: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get available slots",
        )
