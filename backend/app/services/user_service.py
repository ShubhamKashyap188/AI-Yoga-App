"""Business logic service for user operations."""
import logging
from datetime import datetime
from typing import Optional

from bson.objectid import ObjectId
from app.database.mongo import get_database
from app.models.models import User
from app.utils.auth_utils import AuthUtils

logger = logging.getLogger(__name__)


class UserService:
    """Service for user-related operations."""

    def __init__(self):
        self.db = None

    @property
    def users_collection(self):
        db = get_database()
        if db is None:
            return None
        return db.get_collection("users")

    async def get_user_by_email(self, email: str) -> Optional[dict]:
        """Fetch a user by email."""
        users_collection = self.users_collection
        if users_collection is None:
            raise RuntimeError("Database connection not initialized")

        return await users_collection.find_one({"email": email})

    async def get_user_by_id(self, user_id: str) -> Optional[dict]:
        """Fetch a user by MongoDB _id."""
        users_collection = self.users_collection
        if users_collection is None:
            raise RuntimeError("Database connection not initialized")

        return await users_collection.find_one({"_id": ObjectId(user_id)})

    async def create_user(
        self,
        email: str,
        password: str,
        full_name: str,
        age: Optional[int] = None,
    ) -> str:
        """Create a new user record and return the new user id."""
        users_collection = self.users_collection
        if users_collection is None:
            raise RuntimeError("Database connection not initialized")

        hashed_password = AuthUtils.hash_password(password)
        user = User(
            email=email,
            full_name=full_name,
            hashed_password=hashed_password,
            age=age,
        )

        result = await users_collection.insert_one(user.to_dict())
        logger.info(f"Created user {result.inserted_id}")

        return str(result.inserted_id)

    async def get_user_profile_dict(self, user_id: str) -> Optional[dict]:
        """Return user profile data suitable for API response."""
        user = await self.get_user_by_id(user_id)
        if not user:
            return None

        user_data = {**user}
        user_data.pop("hashed_password", None)
        user_data["_id"] = str(user_data["_id"])  # convert ObjectId to string

        return user_data

    async def verify_password(self, user_id: str, password: str) -> bool:
        """Verify hashed password for an existing user."""
        user = await self.get_user_by_id(user_id)
        if not user:
            return False

        return AuthUtils.verify_password(password, user.get("hashed_password", ""))

    async def change_password(self, user_id: str, new_password: str) -> bool:
        """Change a user's password."""
        users_collection = self.users_collection
        if users_collection is None:
            raise RuntimeError("Database connection not initialized")

        hashed_password = AuthUtils.hash_password(new_password)
        result = await users_collection.update_one(
            {"_id": ObjectId(user_id)},
            {
                "$set": {
                    "hashed_password": hashed_password,
                    "updated_at": datetime.utcnow(),
                }
            },
        )

        return result.modified_count > 0
