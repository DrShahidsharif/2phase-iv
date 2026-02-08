# Claude Agent Context: Better Auth & JWT Integration

## Technologies Added
- Better Auth: Authentication library for Next.js with JWT plugin
- python-jose: JWT token decoding and validation for Python
- FastAPI Security dependencies: Authentication via dependency injection
- HTTP Bearer authentication: Standard OAuth2-style token handling

## Key Implementation Details
- JWT token validation using shared BETTER_AUTH_SECRET
- User ID verification by matching JWT sub claim with URL user_id parameter
- FastAPI Security dependency pattern for authentication
- Standard Authorization: Bearer <token> header format
- 401 Unauthorized for invalid tokens, 403 Forbidden for user mismatches

## Architecture Patterns
- Frontend-Backend authentication handshake using shared secrets
- Token-based authentication with expiration validation
- Dependency injection for user context in route handlers
- Standard HTTP status codes for authentication errors
- Separation of JWT utilities from route logic