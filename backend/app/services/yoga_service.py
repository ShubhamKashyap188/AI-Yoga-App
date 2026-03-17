"""Business logic services for yoga functionality."""
import logging
from typing import Optional, List
from bson.objectid import ObjectId
from datetime import datetime
from app.database.mongo import get_database
from app.models.models import YogaPose, YogaProgram
from app.schemas.yoga_schema import PoseCreate, ProgramCreate

logger = logging.getLogger(__name__)


class YogaService:
    """Service for yoga-related operations."""

    def __init__(self):
        """Initialize yoga service."""
        self._db = None
        self._poses_collection = None
        self._programs_collection = None
        self._sessions_collection = None

    @property
    def db(self):
        """Lazy-load database connection."""
        if self._db is None:
            self._db = get_database()
        return self._db

    @property
    def poses_collection(self):
        """Lazy-load poses collection."""
        if self._poses_collection is None:
            db = self.db
            self._poses_collection = db.get_collection("yoga_poses") if db is not None else None
        return self._poses_collection

    @property
    def programs_collection(self):
        """Lazy-load programs collection."""
        if self._programs_collection is None:
            db = self.db
            self._programs_collection = db.get_collection("yoga_programs") if db is not None else None
        return self._programs_collection

    @property
    def sessions_collection(self):
        """Lazy-load sessions collection."""
        if self._sessions_collection is None:
            db = self.db
            self._sessions_collection = db.get_collection("yoga_sessions") if db is not None else None
        return self._sessions_collection

    @staticmethod
    def _normalize_document(document: Optional[dict]) -> Optional[dict]:
        """Convert Mongo types to API-safe primitives."""
        if not document:
            return document
        if "_id" in document:
            document["_id"] = str(document["_id"])
        return document

    async def create_pose(self, pose_data: PoseCreate) -> str:
        """Create a new yoga pose."""
        try:
            pose = YogaPose(
                name=pose_data.name,
                hindi_name=pose_data.sanskrit_name,
                description=pose_data.description,
                image_url=pose_data.image_url,
                difficulty_level=pose_data.difficulty_level,
                benefits=pose_data.benefits,
                precautions=pose_data.precautions,
                contraindications=pose_data.contraindications,
                duration_seconds=pose_data.duration_seconds,
                instructions=pose_data.instructions,
                chakra=pose_data.chakra,
                muscle_groups=pose_data.muscle_groups,
            )

            result = await self.poses_collection.insert_one(pose.to_dict())
            logger.info(f"Created yoga pose: {result.inserted_id}")
            return str(result.inserted_id)

        except Exception as e:
            logger.error(f"Error creating pose: {e}")
            raise

    async def get_pose(self, pose_id: str) -> Optional[dict]:
        """Get a yoga pose by ID."""
        try:
            pose = await self.poses_collection.find_one({"_id": ObjectId(pose_id)})
            return self._normalize_document(pose)

        except Exception as e:
            logger.error(f"Error getting pose: {e}")
            raise

    async def get_all_poses(self, difficulty: Optional[str] = None, limit: int = 100) -> List[dict]:
        """Get all yoga poses with optional filtering."""
        try:
            query = {}
            if difficulty:
                query["difficulty_level"] = difficulty

            poses = await self.poses_collection.find(query).sort("created_at", -1).limit(limit).to_list(length=limit)
            return [self._normalize_document(pose) for pose in poses] if poses else []

        except Exception as e:
            logger.error(f"Error getting poses: {e}")
            raise

    async def create_program(self, program_data: ProgramCreate) -> str:
        """Create a new yoga program."""
        try:
            program = YogaProgram(
                name=program_data.name,
                description=program_data.description,
                difficulty_level=program_data.difficulty_level,
                category=program_data.category,
                duration_days=program_data.duration_days,
                sessions_per_week=program_data.sessions_per_week,
                total_sessions=program_data.total_sessions,
                image_url=program_data.image_url,
                poses=program_data.poses,
                benefits=program_data.benefits,
                price=program_data.price,
                instructor_id=program_data.instructor_id,
            )

            result = await self.programs_collection.insert_one(program.to_dict())
            logger.info(f"Created yoga program: {result.inserted_id}")
            return str(result.inserted_id)

        except Exception as e:
            logger.error(f"Error creating program: {e}")
            raise

    async def get_program(self, program_id: str) -> Optional[dict]:
        """Get a yoga program by ID."""
        try:
            program = await self.programs_collection.find_one({"_id": ObjectId(program_id)})
            return self._normalize_document(program)

        except Exception as e:
            logger.error(f"Error getting program: {e}")
            raise

    async def get_all_programs(self, category: Optional[str] = None, limit: int = 100) -> List[dict]:
        """Get all yoga programs with optional filtering."""
        try:
            query = {}
            if category:
                query["category"] = category

            programs = await self.programs_collection.find(query).sort("created_at", -1).limit(limit).to_list(length=limit)
            return [self._normalize_document(program) for program in programs] if programs else []

        except Exception as e:
            logger.error(f"Error getting programs: {e}")
            raise

    async def get_programs_by_category(self, category: str, limit: int = 20) -> List[dict]:
        """Get yoga programs by category."""
        try:
            programs = await self.programs_collection.find(
                {"category": category}
            ).sort("created_at", -1).limit(limit).to_list(length=limit)
            return [self._normalize_document(program) for program in programs] if programs else []

        except Exception as e:
            logger.error(f"Error getting programs by category: {e}")
            raise

    async def update_program(self, program_id: str, updates: dict) -> bool:
        """Update an existing yoga program."""
        try:
            updates["updated_at"] = datetime.utcnow()
            result = await self.programs_collection.update_one(
                {"_id": ObjectId(program_id)},
                {"$set": updates},
            )
            return result.modified_count > 0
        except Exception as e:
            logger.error(f"Error updating program: {e}")
            raise

    async def search_poses(self, search_term: str, limit: int = 10) -> List[dict]:
        """Search for yoga poses."""
        try:
            poses = await self.poses_collection.find(
                {
                    "$or": [
                        {"name": {"$regex": search_term, "$options": "i"}},
                        {"benefits": {"$regex": search_term, "$options": "i"}},
                        {"description": {"$regex": search_term, "$options": "i"}},
                    ]
                }
            ).limit(limit)
            return [self._normalize_document(pose) async for pose in poses]

        except Exception as e:
            logger.error(f"Error searching poses: {e}")
            raise

    async def start_session(self, user_id: str, program_id: str, session_number: int = 1) -> str:
        """Start a new yoga session."""
        try:
            session = {
                "user_id": user_id,
                "program_id": program_id,
                "session_number": session_number,
                "status": "in_progress",
                "started_at": datetime.utcnow(),
                "completed": False,
            }

            result = await self.sessions_collection.insert_one(session)
            logger.info(f"Started yoga session: {result.inserted_id}")
            return str(result.inserted_id)

        except Exception as e:
            logger.error(f"Error starting session: {e}")
            raise

    async def complete_session(self, session_id: str, notes: Optional[str] = None) -> bool:
        """Complete a yoga session."""
        try:
            result = await self.sessions_collection.update_one(
                {"_id": ObjectId(session_id)},
                {
                    "$set": {
                        "completed": True,
                        "completed_at": datetime.utcnow(),
                        "notes": notes,
                    }
                },
            )

            logger.info(f"Completed yoga session: {session_id}")
            return result.modified_count > 0

        except Exception as e:
            logger.error(f"Error completing session: {e}")
            raise
