from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from typing import Dict
from ..auth.jwt import get_current_user, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
from jose import jwt
from datetime import timedelta, datetime, timezone
from sqlmodel import Session, select
from ..models.user import User, UserCreate, UserLogin
from ..database.connection import get_async_session
from ..config import settings
from jose import JWTError
from typing import Optional

router = APIRouter(prefix="/auth")

security = HTTPBearer()

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=30)  # Default 30 minutes

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


@router.post("/register",
             summary="Register a new user",
             description="Register a new user with email and password.")
async def register(user_data: UserCreate):
    """
    Register a new user with email and password.

    Args:
        user_data: User registration data including email and password

    Returns:
        Dictionary containing success message and user information
    """
    from src.database.connection import AsyncSessionLocal
    async with AsyncSessionLocal() as session:
        # Check if user already exists
        existing_user = await session.execute(
            select(User).where(User.email == user_data.email)
        )
        existing_user = existing_user.first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )

        # Hash the password
        hashed_password = User.hash_password(user_data.password)

        # Create new user
        db_user = User(
            email=user_data.email,
            name=user_data.name,
            hashed_password=hashed_password
        )

        session.add(db_user)
        await session.commit()
        await session.refresh(db_user)

        return {
            "message": "User registered successfully",
            "user": {
                "id": db_user.id,
                "email": db_user.email,
                "name": db_user.name
            }
        }


@router.post("/login",
             summary="Login user",
             description="Authenticate user with email and password.")
async def login(user_credentials: UserLogin):
    """
    Authenticate user with email and password.

    Args:
        user_credentials: User login credentials including email and password

    Returns:
        Dictionary containing access token and user information
    """
    from src.database.connection import AsyncSessionLocal
    async with AsyncSessionLocal() as session:
        # Find user by email
        result = await session.execute(
            select(User).where(User.email == user_credentials.email)
        )
        user = result.scalar_one_or_none()

        if not user or not user.verify_password(user_credentials.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id},
            expires_delta=access_token_expires
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name
            }
        }


@router.post("/logout",
             summary="Logout user",
             description="Invalidate user session (currently just clears local token).")
async def logout():
    """
    Logout user (currently just returns success as token is managed client-side).

    Args:
        None

    Returns:
        Dictionary containing success message
    """
    return {
        "message": "Logged out successfully"
    }


@router.get("/validate-token",
            summary="Validate JWT token",
            description="Validate a JWT token and return user information.")
async def validate_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Validate a JWT token and return user information.

    Args:
        credentials: The HTTP authorization credentials containing the token

    Returns:
        Dictionary containing token validity information
    """
    try:
        token = credentials.credentials

        # Verify and decode the token
        payload = verify_token(token)

        # Extract user ID and expiration time
        user_id = payload.get("sub")
        exp = payload.get("exp")

        return {
            "valid": True,
            "user_id": user_id,
            "expires_at": exp,
            "message": "Token is valid"
        }
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error validating token: {str(e)}"
        )