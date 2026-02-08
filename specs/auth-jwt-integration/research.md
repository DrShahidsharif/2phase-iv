# Research: Better Auth & JWT Integration

## Decision: JWT Library Selection (PyJWT vs python-jose)
**Rationale**: Both libraries can decode and validate JWT tokens, but python-jose is more actively maintained and has better async support. For FastAPI projects, python-jose is generally preferred due to better integration with async operations.

**Alternatives considered**:
- PyJWT: Simpler, widely used, but requires additional packages for crypto support
- python-jose: Built-in crypto support, better async compatibility, more comprehensive
- authlib: More comprehensive but potentially overkill for basic JWT validation

## Decision: Better Auth JWT Plugin Configuration
**Rationale**: Better Auth's JWT plugin will generate tokens with standard claims including `sub` (subject/user ID), `iat` (issued at), and `exp` (expiration). The plugin needs to be configured with the same `BETTER_AUTH_SECRET` that the backend will use for validation.

**Alternatives considered**: Custom JWT generation vs using Better Auth's built-in plugin - the plugin is preferred for consistency and maintenance.

## Decision: FastAPI Security Dependency Pattern
**Rationale**: Using FastAPI's dependency injection system with Security dependencies is the idiomatic way to handle authentication. Creating a `get_current_user` dependency allows easy injection of user context into route handlers while maintaining clean separation of concerns.

**Alternatives considered**: Middleware vs dependencies - dependencies provide more flexibility and better integration with FastAPI's type system.

## Decision: Token Extraction and Validation Flow
**Rationale**: Following the standard OAuth2 Bearer token pattern ensures compatibility with existing tools and standards. Extracting from Authorization header, validating signature, checking expiration, and comparing user IDs provides comprehensive security.

**Alternatives considered**: Different header names or token formats - Bearer tokens in Authorization header is the standard approach.

## Decision: Error Handling Strategy
**Rationale**: Using HTTP 401 for invalid/missing tokens and 403 for authorization failures (user mismatch) follows standard HTTP status code semantics and makes client-side error handling predictable.

**Alternatives considered**: Custom error codes vs standard HTTP codes - standard codes are preferred for interoperability.