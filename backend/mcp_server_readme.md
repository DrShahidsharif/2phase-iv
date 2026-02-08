# MCP (Model Context Protocol) Server for Todo AI Chatbot

The MCP Server implements the required tools for the Todo AI Chatbot using FastAPI, SQLModel, and Neon PostgreSQL.

## Overview

This server provides 5 essential tools for AI agents to interact with the task management system:

1. **add_task**: Creates a new task in the database
2. **list_tasks**: Fetches tasks (all/pending/completed) for a specific user
3. **complete_task**: Marks a specific task as completed
4. **delete_task**: Permanently deletes a task
5. **update_task**: Updates title/description of a task

## Architecture

The MCP server is built with:
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLModel**: Combines SQLAlchemy and Pydantic for database modeling
- **Neon PostgreSQL**: Cloud-native PostgreSQL database
- **Stateless Design**: Each tool call uses a fresh database session

## Endpoints

All endpoints follow the pattern `/tools/{operation}`:

- `POST /tools/add_task` - Create a new task
- `GET /tools/list_tasks` - List tasks with optional status filter
- `POST /tools/complete_task` - Mark task as completed
- `POST /tools/delete_task` - Delete a task permanently
- `POST /tools/update_task` - Update task details

## Parameters

Most endpoints require:
- `user_id`: The ID of the user performing the operation
- Additional parameters specific to each operation

## Compatibility

The server is designed to be compatible with AI Agents SDKs (including OpenAI and Groq), allowing the TaskAgent to seamlessly call these tools through natural language processing regardless of the underlying AI provider.

## Error Handling

- Comprehensive error handling with appropriate HTTP status codes
- Detailed error messages for debugging
- Validation of user permissions and data integrity

## Setup

1. Install dependencies: `pip install -r mcp_requirements.txt`
2. Set up environment variables (DATABASE_URL, etc.)
3. Start the server: `python -m uvicorn src.mcp_server:app --host 0.0.0.0 --port 8001`

## Security

- User isolation: Users can only access their own tasks
- Input validation: All parameters are validated
- Session management: Stateless design with proper session handling