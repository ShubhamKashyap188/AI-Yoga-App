"""Authentication API routes."""
import logging
from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.user_schema import (
    UserRegisterRequest,
    UserLoginRequest,
    TokenResponse,
    TokenRefreshRequest,
    ChangePasswordRequest,
    UserProfile,
)
from app.services.user_service import UserService
from app.utils.auth_utils import AuthUtils
from app.api.dependencies import get_current_user_id

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse)
async def register(request: UserRegisterRequest):
    """Register a new user."""
    try:
        user_service = UserService()
        # Check if user exists
        existing_user = await user_service.get_user_by_email(request.email)

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        # Create user
        user_id = await user_service.create_user(
            email=request.email,
            password=request.password,
            full_name=request.full_name,
            age=request.age,
        )

        # Create tokens
        access_token = AuthUtils.create_access_token({"sub": user_id})
        refresh_token = AuthUtils.create_refresh_token({"sub": user_id})

        user = await user_service.get_user_profile_dict(user_id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            user=user,
        )

    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during register: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error registering user: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to register user",
        )


@router.post("/login", response_model=TokenResponse)
async def login(request: UserLoginRequest):
    """Login user."""
    try:
        user_service = UserService()
        # Get user by email
        user = await user_service.get_user_by_email(request.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        # Verify password
        if not AuthUtils.verify_password(request.password, user["hashed_password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        # Create tokens
        user_id = str(user["_id"])
        access_token = AuthUtils.create_access_token({"sub": user_id})
        refresh_token = AuthUtils.create_refresh_token({"sub": user_id})

        user_profile = await user_service.get_user_profile_dict(user_id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            user=user_profile,
        )

    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during login: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error logging in: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to login",
        )


@router.post("/refresh")
async def refresh_token(request: TokenRefreshRequest):
    """Refresh access token."""
    try:
        # Verify refresh token
        payload = AuthUtils.verify_token(request.refresh_token)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
            )

        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload",
            )

        # Create new access token
        access_token = AuthUtils.create_access_token({"sub": user_id})

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error refreshing token: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to refresh token",
        )


@router.post("/change-password")
async def change_password(
    request: ChangePasswordRequest,
    current_user_id: str = Depends(get_current_user_id),
):
    """Change user password."""
    try:
        user_service = UserService()
        # Verify old password
        is_valid = await user_service.verify_password(
            current_user_id,
            request.old_password,
        )
        if not is_valid:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Current password is incorrect",
            )

        # Change password
        success = await user_service.change_password(
            current_user_id,
            request.new_password,
        )

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to change password",
            )

        return {"message": "Password changed successfully"}

    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during change password: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error changing password: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to change password",
        )


@router.get("/me", response_model=UserProfile)
async def get_current_user_profile(current_user_id: str = Depends(get_current_user_id)):
    """Get authenticated user profile."""
    try:
        user_service = UserService()
        user = await user_service.get_user_profile_dict(current_user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        return user
    except HTTPException:
        raise
    except RuntimeError as e:
        logger.error(f"Database unavailable during profile fetch: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not available. Please start MongoDB and try again.",
        )
    except Exception as e:
        logger.error(f"Error fetching profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch user profile",
        )
