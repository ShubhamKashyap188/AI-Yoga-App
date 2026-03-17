"""Business logic services for bookings."""
import logging
from typing import Optional, List
from bson.objectid import ObjectId
from datetime import datetime
from app.database.mongo import get_database
from app.models.models import ClassBooking, Instructor

logger = logging.getLogger(__name__)


class BookingService:
    """Service for booking-related operations."""

    def __init__(self):
        """Initialize booking service."""
        self.db = get_database()
        self.bookings_collection = self.db.get_collection("class_bookings") if self.db else None
        self.instructors_collection = self.db.get_collection("instructors") if self.db else None

    def _ensure_collections(self):
        """Rehydrate collection handles after app startup if needed."""
        if self.bookings_collection is not None and self.instructors_collection is not None:
            return

        self.db = get_database()
        if self.db is None:
            raise RuntimeError("Database connection not initialized")
        self.bookings_collection = self.db.get_collection("class_bookings")
        self.instructors_collection = self.db.get_collection("instructors")

    @staticmethod
    def _normalize_document(document: Optional[dict]) -> Optional[dict]:
        """Convert Mongo types to API-safe primitives."""
        if not document:
            return document
        if "_id" in document:
            document["_id"] = str(document["_id"])
        return document

    async def create_booking(
        self,
        user_id: str,
        instructor_id: str,
        class_type: str,
        scheduled_time: datetime,
        duration_minutes: int = 60,
        notes: Optional[str] = None,
    ) -> str:
        """Create a new class booking."""
        try:
            self._ensure_collections()
            # Check if instructor exists
            instructor = await self.instructors_collection.find_one(
                {"_id": ObjectId(instructor_id)}
            )
            if not instructor:
                raise ValueError(f"Instructor {instructor_id} not found")

            booking = ClassBooking(
                user_id=user_id,
                instructor_id=instructor_id,
                class_type=class_type,
                scheduled_time=scheduled_time,
                duration_minutes=duration_minutes,
                notes=notes,
            )

            result = await self.bookings_collection.insert_one(booking.to_dict())
            logger.info(f"Created booking: {result.inserted_id}")
            return str(result.inserted_id)

        except Exception as e:
            logger.error(f"Error creating booking: {e}")
            raise

    async def get_booking(self, booking_id: str) -> Optional[dict]:
        """Get a booking by ID."""
        try:
            self._ensure_collections()
            booking = await self.bookings_collection.find_one(
                {"_id": ObjectId(booking_id)}
            )
            return self._normalize_document(booking)

        except Exception as e:
            logger.error(f"Error getting booking: {e}")
            raise

    async def get_user_bookings(self, user_id: str) -> List[dict]:
        """Get all bookings for a user."""
        try:
            self._ensure_collections()
            bookings = self.bookings_collection.find(
                {"user_id": user_id}
            ).sort("scheduled_time", -1)
            return [
                self._normalize_document(booking)
                async for booking in bookings
            ]

        except Exception as e:
            logger.error(f"Error getting user bookings: {e}")
            raise

    async def get_instructor_bookings(self, instructor_id: str) -> List[dict]:
        """Get all bookings for an instructor."""
        try:
            self._ensure_collections()
            bookings = self.bookings_collection.find(
                {"instructor_id": instructor_id}
            ).sort("scheduled_time", -1)
            return [
                self._normalize_document(booking)
                async for booking in bookings
            ]

        except Exception as e:
            logger.error(f"Error getting instructor bookings: {e}")
            raise

    async def update_booking(self, booking_id: str, updates: dict) -> bool:
        """Update a booking."""
        try:
            self._ensure_collections()
            updates["updated_at"] = datetime.utcnow()
            result = await self.bookings_collection.update_one(
                {"_id": ObjectId(booking_id)},
                {"$set": updates},
            )

            logger.info(f"Updated booking: {booking_id}")
            return result.modified_count > 0

        except Exception as e:
            logger.error(f"Error updating booking: {e}")
            raise

    async def cancel_booking(
        self,
        booking_id: str,
        reason: str,
    ) -> bool:
        """Cancel a booking."""
        try:
            self._ensure_collections()
            result = await self.bookings_collection.update_one(
                {"_id": ObjectId(booking_id)},
                {
                    "$set": {
                        "status": "cancelled",
                        "cancellation_reason": reason,
                        "cancelled_at": datetime.utcnow(),
                        "updated_at": datetime.utcnow(),
                    }
                },
            )

            logger.info(f"Cancelled booking: {booking_id}")
            return result.modified_count > 0

        except Exception as e:
            logger.error(f"Error cancelling booking: {e}")
            raise

    async def create_instructor(
        self,
        name: str,
        email: str,
        bio: str,
        specializations: List[str],
        experience_years: int,
        hourly_rate: float,
        image_url: Optional[str] = None,
    ) -> str:
        """Create a new instructor."""
        try:
            self._ensure_collections()
            instructor = Instructor(
                name=name,
                email=email,
                bio=bio,
                specializations=specializations,
                experience_years=experience_years,
                hourly_rate=hourly_rate,
                image_url=image_url,
            )

            result = await self.instructors_collection.insert_one(instructor.to_dict())
            logger.info(f"Created instructor: {result.inserted_id}")
            return str(result.inserted_id)

        except Exception as e:
            logger.error(f"Error creating instructor: {e}")
            raise

    async def get_instructor(self, instructor_id: str) -> Optional[dict]:
        """Get an instructor by ID."""
        try:
            self._ensure_collections()
            instructor = await self.instructors_collection.find_one(
                {"_id": ObjectId(instructor_id)}
            )
            return self._normalize_document(instructor)

        except Exception as e:
            logger.error(f"Error getting instructor: {e}")
            raise

    async def get_all_instructors(self, limit: int = 100) -> List[dict]:
        """Get all instructors."""
        try:
            self._ensure_collections()
            instructors = self.instructors_collection.find().sort("created_at", -1).limit(limit)
            return [
                self._normalize_document(instructor)
                async for instructor in instructors
            ]

        except Exception as e:
            logger.error(f"Error getting instructors: {e}")
            raise

    async def get_instructors_by_specialization(
        self,
        specialization: str,
        limit: int = 20,
    ) -> List[dict]:
        """Get instructors by specialization."""
        try:
            self._ensure_collections()
            instructors = self.instructors_collection.find(
                {"specializations": specialization}
            ).sort("created_at", -1).limit(limit)
            return [
                self._normalize_document(instructor)
                async for instructor in instructors
            ]

        except Exception as e:
            logger.error(f"Error getting instructors by specialization: {e}")
            raise

    async def get_available_slots(self, instructor_id: str, date: str) -> List[str]:
        """Return available hourly slots for an instructor on a given date."""
        self._ensure_collections()

        try:
            # Validate instructor exists
            instructor = await self.instructors_collection.find_one({"_id": ObjectId(instructor_id)})
            if not instructor:
                return []

            day_start = datetime.fromisoformat(f"{date}T00:00:00")
            day_end = datetime.fromisoformat(f"{date}T23:59:59")

            # Basic schedule window; can be replaced by per-instructor schedules later.
            all_slots = [
                "06:00",
                "07:00",
                "08:00",
                "09:00",
                "10:00",
                "11:00",
                "16:00",
                "17:00",
                "18:00",
                "19:00",
            ]

            bookings = await self.bookings_collection.find(
                {
                    "instructor_id": instructor_id,
                    "scheduled_time": {"$gte": day_start, "$lte": day_end},
                    "status": {"$ne": "cancelled"},
                }
            ).to_list(length=200)

            booked_slots = {booking["scheduled_time"].strftime("%H:%M") for booking in bookings}
            return [slot for slot in all_slots if slot not in booked_slots]
        except Exception as e:
            logger.error(f"Error getting available slots: {e}")
            raise

    async def get_all_bookings(self, limit: int = 200) -> List[dict]:
        """Get all bookings for admin dashboards."""
        self._ensure_collections()
        cursor = self.bookings_collection.find().sort("created_at", -1).limit(limit)
        return [self._normalize_document(item) async for item in cursor]

    async def update_instructor(self, instructor_id: str, updates: dict) -> bool:
        """Update an existing instructor."""
        self._ensure_collections()
        updates["updated_at"] = datetime.utcnow()
        result = await self.instructors_collection.update_one(
            {"_id": ObjectId(instructor_id)},
            {"$set": updates},
        )
        return result.modified_count > 0
