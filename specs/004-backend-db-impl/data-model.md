# Data Model: Backend Database Implementation

## Task Entity

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for each task
- `user_id`: String/UUID (Indexed) - Links task to user who owns it
- `title`: String (Required, Max length: 255) - Brief description of the task
- `description`: String (Optional, Max length: 1000) - Detailed information about the task
- `is_completed`: Boolean (Default: False) - Completion status of the task
- `created_at`: DateTime (Auto-generated) - Timestamp when task was created
- `updated_at`: DateTime (Auto-generated) - Timestamp when task was last updated

**Relationships**:
- Belongs to: User entity (via user_id foreign key reference)
- Access control: All operations must be filtered by user_id for data isolation

**Validation Rules**:
- `title` must not be empty or whitespace only
- `user_id` must match the authenticated user's ID in the request
- `is_completed` can only be modified by the task owner
- `created_at` is immutable after creation
- `updated_at` is automatically updated on any modification

**State Transitions**:
- `is_completed` can transition from False to True (complete) or True to False (incomplete)
- All other fields can be updated except `id` and `created_at`

## User Entity

**Fields**:
- `id`: String/UUID (Primary Key) - Unique identifier for each user
- `email`: String (Required, Unique) - User's email address
- `name`: String (Optional) - User's display name
- `created_at`: DateTime (Auto-generated) - Timestamp when user account was created

**Relationships**:
- Has many: Task entities (via user_id foreign key reference)

**Validation Rules**:
- `email` must be a valid email format and unique across users
- `id` is immutable once created