# Data Model: AI Chatbot Integration with Groq & Glassmorphism UI

**Feature**: AI Chatbot Integration (Phase-III) with Groq & Modern Glassmorphism UI
**Date**: 2026-01-18

## Entities

### Conversation
Represents a user's chat session with the AI assistant, containing metadata and linked messages

**Fields**:
- id: str (Primary Key) - Unique identifier for the conversation
- user_id: str - ID of the user who owns this conversation
- title: str - Title of the conversation (default: "New Conversation")
- created_at: datetime - Timestamp when conversation was created
- updated_at: datetime - Timestamp when conversation was last updated

**Validation Rules**:
- user_id must exist in users table
- title length maximum 255 characters
- created_at and updated_at automatically managed

### Message
Individual exchanges within a conversation, including user input and AI responses with timestamps

**Fields**:
- id: str (Primary Key) - Unique identifier for the message
- conversation_id: str (Foreign Key) - ID of the conversation this message belongs to
- user_id: str - ID of the user who sent this message
- role: MessageType (Enum) - Role of the message sender (user, assistant, system)
- content: str - Content of the message
- timestamp: datetime - Timestamp when message was sent
- message_metadata: Optional[dict] - Additional metadata about the message (stored as JSON)

**Validation Rules**:
- conversation_id must exist in conversations table
- user_id must match the conversation owner
- role must be one of the defined enum values
- content cannot be empty

### Task
User's todo items that can be managed through AI interactions, with title, description, completion status, and user ownership

**Fields**:
- id: str (Primary Key) - Unique identifier for the task
- title: str - Title of the task
- description: Optional[str] - Description of the task
- is_completed: bool - Whether the task is completed (default: False)
- user_id: str - ID of the user who owns this task
- created_at: datetime - Timestamp when task was created
- updated_at: datetime - Timestamp when task was last updated

**Validation Rules**:
- user_id must exist in users table
- title cannot be empty
- Only the task owner can access/update the task
- updated_at automatically updated on changes

## Relationships

- Conversation (1) ←→ (Many) Message: A conversation contains many messages
- User (1) ←→ (Many) Conversation: A user owns many conversations
- User (1) ←→ (Many) Task: A user owns many tasks
- Conversation (1) ←→ (Many) Task: Tasks are associated with conversations through messages

## State Transitions

### Task State Transitions
- Created → Active: When a task is first added (is_completed = False)
- Active → Completed: When complete_task MCP tool is called (is_completed = True)
- Completed → Active: When update_task MCP tool sets is_completed = False

### Message Role Transitions
- User: When user sends a message
- Assistant: When AI generates a response
- System: When system generates notifications (future use)

## Indexes

- Conversation.user_id: For efficient user-based queries
- Message.conversation_id: For efficient conversation history retrieval
- Message.user_id: For user-based message queries
- Message.timestamp: For chronological ordering
- Task.user_id: For user-based task queries
- Task.is_completed: For status-based queries