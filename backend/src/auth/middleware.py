from fastapi import Request, HTTPException, status
from .jwt import verify_token, verify_user_id_match
from typing import Dict

async def auth_middleware(request: Request, call_next):
    """
    Authentication middleware to validate JWT tokens on protected routes.
    """
    # Skip auth for health check and root endpoints
    if request.url.path in ["/", "/health"]:
        return await call_next(request)

    # Check if this is an auth validation endpoint (to be added later)
    if request.url.path.startswith("/auth/"):
        return await call_next(request)

    # For API routes that require authentication
    if request.url.path.startswith("/api/"):
        # Extract token from Authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization header missing or invalid format"
            )

        token = auth_header.split(" ")[1]  # Get the token part after "Bearer "

        try:
            # Verify the token
            payload = verify_token(token)
            token_user_id = payload.get("sub")

            # Extract user_id from URL path (assuming format /api/{user_id}/...)
            path_parts = request.url.path.strip("/").split("/")
            if len(path_parts) >= 3 and path_parts[0] == "api":
                url_user_id = path_parts[1]

                # Verify that token user ID matches URL user ID
                verify_user_id_match(token_user_id, url_user_id)

            # Add user info to request state for use in route handlers
            request.state.user = {"user_id": token_user_id}

        except HTTPException:
            # Re-raise HTTP exceptions (like 401, 403)
            raise
        except Exception:
            # Handle any other JWT-related errors
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )

    response = await call_next(request)
    return response