<!--
Sync Impact Report:
- Version change: 1.0.0 → 2.0.0 (Major update for Phase III AI-Powered Todo Chatbot)
- Modified principles: All existing principles updated to incorporate AI chatbot requirements
- Added sections: VII. Agentic-First Interaction, VIII. Stateless AI Architecture, IX. Tool-Based Execution, X. AI-Powered Multi-User Isolation
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md - updated to reflect AI principles
  - ✅ .specify/templates/spec-template.md - updated for AI requirements
  - ✅ .specify/templates/tasks-template.md - updated for AI task types
  - ⚠️  .specify/templates/commands/*.md - review for AI agent compatibility
- Follow-up TODOs: None
-->

# Todo Full-Stack Web Application Constitution

## Core Principles

### I. Spec-Driven Development
All implementations must be based on formal specifications using Claude Code and Spec-Kit Plus. No manual coding is allowed; all development follows the Write spec → Generate plan → Break into tasks → Implement workflow. This principle extends to AI agent development where all conversational logic must be based on formal specifications.

### II. RESTful Standards Compliance
Strict adherence to HTTP methods and status codes for all API endpoints. All endpoints must follow RESTful conventions with proper GET, POST, PUT, DELETE, and PATCH operations implemented consistently. This includes AI agent MCP endpoints that must follow RESTful patterns for tool-based execution.

### III. Type Safety Through SQLModel
Full use of SQLModel for unified Schema/ORM definitions across all database interactions. All data models must be strongly typed with proper validation and relationship mapping. This includes Conversation and Message tables for storing chat history to maintain context across stateless AI requests.

### IV. Security-First Architecture
Authentication and authorization must be implemented using Better Auth with JWT tokens. All API endpoints require valid JWT tokens and enforce user isolation through {user_id} path parameters. AI endpoints must also verify JWT tokens and ensure agents only access tasks belonging to authenticated users.

### V. Full-Stack Integration
Seamless integration between Next.js frontend and FastAPI backend with consistent data flow. All API calls must include proper JWT token headers and handle authentication errors gracefully. This extends to AI-powered interfaces integrating OpenAI ChatKit for conversational UI.

### VI. Multi-Tenancy by Design
Every API endpoint must include {user_id} in the path to ensure proper user data isolation. All database queries must be filtered by the authenticated user's ID to prevent unauthorized data access. This applies to all AI agent operations which must maintain strict user data separation.

### VII. Agentic-First Interaction
The primary interface shifts from manual UI clicks to natural language commands. All user interactions must support conversational input through AI agents, enabling commands like "Add a task to buy milk" or "What's pending?" to be processed accurately via intent mapping to backend operations.

### VIII. Stateless AI Architecture
The chat endpoint and MCP tools must remain stateless, persisting all session and task data to the Neon PostgreSQL database. AI agents must not maintain in-memory state between requests; all conversation context must be retrieved from and stored to the database to ensure scalability and reliability.

### IX. Tool-Based Execution
AI agents must not "hallucinate" task management; they must exclusively use defined MCP tools for all CRUD operations. All task-related AI responses must include a `tool_calls` array in the API response, ensuring all operations are executed through verified backend tools rather than simulated responses.

### X. AI-Powered Multi-User Isolation
Every AI request must verify the JWT token and ensure the agent only accesses tasks belonging to the authenticated user. AI agents must implement proper authentication checks and enforce user data isolation through token validation and user-specific filtering of all operations.

## Technology Stack Requirements

- Frontend: Next.js 16+ (App Router) with responsive design and OpenAI ChatKit integration
- Backend: Python FastAPI with async support for AI agent endpoints
- ORM: SQLModel with Neon Serverless PostgreSQL for all data models including Conversation and Message tables
- Authentication: Better Auth with JWT integration for all AI requests
- Database: Neon Serverless PostgreSQL with environment variable connections for persistent state
- AI Framework: OpenAI Agents SDK for conversational logic
- Protocol: MCP server using Official MCP SDK to expose task operations (add, list, update, delete, complete)
- API: RESTful endpoints with proper error handling, documentation, and AI-compatible response formats

## Development Workflow

- All endpoints must include {user_id} in the path for user isolation
- Response format: JSON only for all API communications, with `tool_calls` array for AI operations
- Environment variables: NEON_DATABASE_URL for database connection, BETTER_AUTH_SECRET for JWT signing, GROQ_API_KEY for AI services
- API endpoints must implement: GET /api/{user_id}/tasks, POST /api/{user_id}/tasks, GET /api/{user_id}/tasks/{id}, PUT /api/{user_id}/tasks/{id}, DELETE /api/{user_id}/tasks/{id}, PATCH /api/{user_id}/tasks/{id}/complete
- MCP tools must implement: add_task, list_tasks, update_task, delete_task, complete_task operations accessible to AI agents
- All endpoints must require valid JWT tokens and return 401 Unauthorized for invalid requests
- AI endpoints must return structured responses with `tool_calls` arrays for all task-related operations
- Conversation history must be stored in 'Conversation' and 'Message' tables to maintain context across stateless requests

## Governance

All implementations must follow the Agentic Dev Stack workflow and achieve zero manual code edits. All changes must be agent-generated via Claude Code. Code quality must maintain PEP 8 compliance with descriptive docstrings. Auto-generated OpenAPI documentation must be fully annotated for all endpoints. AI agent responses must include proper `tool_calls` arrays for all task operations, and all AI interactions must comply with security-first architecture and multi-user isolation principles.

**Version**: 2.0.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-17
