# Quickstart Guide: Better Auth & JWT Integration

## Prerequisites
- Node.js 18+ for frontend (Next.js)
- Python 3.10+ for backend (FastAPI)
- Better Auth configured in Next.js project
- Existing backend from Spec 1 (task endpoints) already implemented

## Setup Instructions

### 1. Frontend Configuration
```bash
# Navigate to your frontend directory
cd frontend  # or wherever your Next.js app is located

# Install Better Auth with JWT plugin
npm install better-auth
```

### 2. Configure Better Auth with JWT
Create or update your Better Auth configuration:

```javascript
// lib/auth/better-auth-config.js
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";

export const auth = betterAuth({
  // Your existing auth configuration
  plugins: [
    jwt({
      secret: process.env.BETTER_AUTH_SECRET,
      expiresIn: "7d"  // Adjust as needed
    })
  ]
});
```

### 3. Set Environment Variables
Create or update your environment file:

```env
# frontend/.env.local
BETTER_AUTH_SECRET=your-super-secret-key-here

# backend/.env
BETTER_AUTH_SECRET=your-super-secret-key-here
```

### 4. Backend Installation
```bash
# Navigate to your backend directory
cd backend

# Install JWT library
pip install python-jose[cryptography]
```

### 5. Create Auth Utilities Module
Create a module to handle JWT validation:

```python
# backend/src/auth/jwt.py
from jose import JWTError, jwt
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
from typing import Dict, Optional

# Get secret from environment
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
if not SECRET_KEY:
    raise ValueError("BETTER_AUTH_SECRET environment variable must be set")

ALGORITHM = "HS256"

security = HTTPBearer()

def verify_token(token: str) -> Dict:
    """
    Verify and decode JWT token.
    Returns the token payload if valid, raises HTTPException if invalid.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    FastAPI dependency to get current user from JWT token.
    """
    token = credentials.credentials
    payload = verify_token(token)

    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

    return {"user_id": user_id}
```

## Running the Integrated System

### 1. Start the Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### 2. Make Authenticated Requests
```bash
# Example of making an authenticated request
curl -X GET "http://localhost:8000/api/user123/tasks" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

## Testing Authentication

### Manual Token Validation
1. Obtain a JWT token from your Better Auth login
2. Use the token in your API requests with the `Authorization: Bearer <token>` header
3. Verify that requests without tokens return 401 Unauthorized
4. Verify that requests with valid tokens work properly
5. Verify that user ID mismatch returns 403 Forbidden

### Environment Setup Verification
```bash
# Verify environment variables are set
echo $BETTER_AUTH_SECRET  # Should show your secret
```