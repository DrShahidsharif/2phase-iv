# Data Model: Dashboard Task Management UI

## Dashboard Entity
**Fields**:
- `user_id` (string) - Identifier for the authenticated user
- `layout_state` (object) - Responsive layout configuration for sidebar/main content
- `loading_state` (boolean) - Tracks loading status for data fetching

**Relationships**:
- Related to: User entity through user_id foreign key
- Contains: TaskList component with multiple TaskItem entities

**Validation Rules**:
- user_id must match the authenticated user's ID from JWT token
- layout_state must be valid responsive configuration

## TaskItem Entity
**Fields**:
- `id` (string) - Unique identifier for the task
- `title` (string) - Task title/content
- `is_completed` (boolean) - Completion status
- `user_id` (string) - Owner of the task
- `created_at` (datetime) - Timestamp when task was created
- `updated_at` (datetime) - Timestamp when task was last updated

**Relationships**:
- Related to: User entity via user_id foreign key
- Part of: TaskList container component

**Validation Rules**:
- title must not be empty
- user_id must match the authenticated user's ID
- id must be unique within user's tasks

## TaskList Entity
**Fields**:
- `tasks` (array<TaskItem>) - Collection of task items
- `filter_state` (string) - Current filter state (all, completed, active)
- `sort_order` (string) - Sorting configuration (created_date, title, etc.)

**Relationships**:
- Contains: Multiple TaskItem entities
- Associated with: Single authenticated user

**Validation Rules**:
- All contained tasks must belong to the same user_id
- Maximum of 100 tasks for performance optimization

## AddTask Form Entity
**Fields**:
- `input_value` (string) - Current value in the quick add input
- `submit_status` (string) - Status of the last submission (idle, submitting, success, error)

**Validation Rules**:
- input_value must not be empty or whitespace only
- input_value length must be within reasonable limits (e.g., max 500 characters)

## EmptyState Entity
**Fields**:
- `has_tasks` (boolean) - Whether the user has any tasks
- `cta_text` (string) - Call-to-action text for new users

**Validation Rules**:
- has_tasks must be synchronized with actual task count
- cta_text must be appropriate for empty state context

## UserProfile Entity (in Sidebar)
**Fields**:
- `user_id` (string) - Unique identifier for the user
- `display_name` (string) - User's display name
- `avatar_url` (string, optional) - URL to user's avatar image
- `sign_out_handler` (function) - Function to handle sign out

**Validation Rules**:
- user_id must match authenticated user's ID
- display_name must not be empty