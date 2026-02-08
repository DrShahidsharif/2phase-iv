# Data Model: Better Auth & JWT Integration

## JWT Token Entity

**Claims**:
- `sub` (Subject): User identifier from Better Auth (string)
- `iat` (Issued At): Unix timestamp when token was issued (integer)
- `exp` (Expiration Time): Unix timestamp when token expires (integer)
- `jti` (JWT ID): Unique identifier for the token (string, optional)
- `aud` (Audience): Intended recipient of the token (string, optional)
- `iss` (Issuer): Issuer of the token (string, optional)

**Validation Rules**:
- `exp` must be in the future (not expired)
- `iat` must be in the past (not from the future)
- Signature must match using shared `BETTER_AUTH_SECRET`
- `sub` claim must match the user_id in the URL path for user-specific endpoints

**State Transitions**:
- Active (before expiration) → Expired (after expiration time)
- Valid → Invalid (if signature verification fails)

## AuthenticatedUser Entity

**Fields**:
- `id`: String (from JWT `sub` claim) - Unique identifier for the authenticated user
- `is_authenticated`: Boolean - Whether the user has a valid JWT token
- `token_expires_at`: DateTime - When the current token expires
- `permissions`: List[String] - User's access permissions (derived from token)

**Relationships**:
- Related to: User entity in the database (via user_id foreign key reference)
- Access control: All operations must be validated against this user's permissions

**Validation Rules**:
- `id` must match the `sub` claim in the validated JWT token
- `is_authenticated` is True only if token validation passes
- `token_expires_at` must be after current time for valid authentication