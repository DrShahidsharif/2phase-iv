# Orchestrator Agent

The Orchestrator agent handles conversation history fetching from Neon DB, maintains statelessness, and routes tasks to TaskAgent.

## Overview

The Orchestrator agent serves as the central coordinator for managing conversation state and task distribution. It fetches conversation history from Neon PostgreSQL database, maintains a stateless architecture, and efficiently routes tasks to the appropriate agents.

## Features

- Fetches conversation history from Neon DB
- Maintains statelessness for scalability
- Routes tasks to TaskAgent with proper context
- Handles conversation context preservation
- Provides logging and monitoring capabilities

## Configuration

The agent can be configured using the following environment variables:

- `NEON_DB_URL`: Connection string for Neon PostgreSQL database
- `TASK_AGENT_ENDPOINT`: Endpoint URL for the TaskAgent service
- `MAX_CONVERSATION_HISTORY`: Maximum number of conversation entries to fetch (default: 50)

## Usage

```python
import asyncio
from orchestrator import OrchestratorAgent

async def main():
    orchestrator = OrchestratorAgent()

    # Define a task to be processed
    task = {
        "type": "analyze_code",
        "params": {
            "file_path": "src/example.py",
            "analysis_type": "security_review"
        }
    }

    # Process request with conversation context
    result = await orchestrator.process_request("conversation_123", task)
    print(result)

# Run the example
asyncio.run(main())
```

## Database Schema

The orchestrator expects a `conversations` table with the following structure:

```sql
CREATE TABLE conversations (
    id SERIAL PRIMARY KEY,
    conversation_id VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    role VARCHAR(50) NOT NULL,  -- 'user', 'assistant', etc.
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    metadata JSONB
);
```

## Dependencies

- `psycopg[binary]`: PostgreSQL adapter for Python
- `python-dotenv`: Environment variable management
- `asyncio`: Asynchronous programming library

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   User Input    │───▶│  Orchestrator   │───▶│   TaskAgent     │
│                 │    │                 │    │                 │
└─────────────────┘    │ • Fetch history │    └─────────────────┘
                       │ • Maintain state│
                       │ • Route tasks   │
                       └─────────────────┘
                              │
                       ┌──────────────────┐
                       │  Neon PostgreSQL │
                       │  Conversation DB │
                       └──────────────────┘
```

## Error Handling

The Orchestrator agent implements comprehensive error handling:

- Database connection failures
- Invalid conversation IDs
- Task routing failures
- Network timeouts
- Malformed task requests

All errors are logged appropriately and meaningful error messages are returned to the caller.

## Security

- Environment variables are used for sensitive configuration
- Connection to Neon DB uses encrypted connections
- Input validation is performed on all requests
- SQL injection prevention through parameterized queries