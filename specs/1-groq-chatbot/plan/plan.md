# Implementation Plan: Full-Stack AI Chatbot Integration with Groq & Glassmorphism UI

**Feature**: AI Chatbot Integration (Phase-III) with Groq & Modern Glassmorphism UI
**Branch**: 1-groq-chatbot
**Created**: 2026-01-18
**Status**: Draft

## Technical Context

This implementation plan covers the integration of a stateless AI chatbot using Groq API (Llama-3.3-70b) that manages tasks via MCP tools and features a high-end animated UI. The system consists of:

- Backend AI service using Groq API with OpenAI-compatible SDK
- Stateless orchestrator with conversation history persistence
- Glassmorphism UI with Framer Motion animations
- MCP tool integration for task management operations

## Constitution Check

All planned implementations will adhere to the project's constitution:
- Spec-driven development: All changes based on formal specifications
- RESTful standards compliance: Proper HTTP methods and status codes
- Type safety through SQLModel: Strong typing for all data models
- Security-first architecture: JWT authentication and user isolation
- Full-stack integration: Consistent data flow between frontend and backend
- Multi-tenancy by design: User data isolation through {user_id} path parameters
- Agentic-first interaction: Natural language command processing
- Stateless AI architecture: Conversation history stored in database
- Tool-based execution: AI uses MCP tools rather than hallucination
- AI-powered multi-user isolation: JWT token verification for all operations

## Gates

### Pre-Implementation Gates

- [x] Feature specification approved and complete
- [x] Architecture decisions documented
- [x] Dependencies identified and validated
- [x] Security considerations addressed
- [x] Performance requirements defined

### Implementation Gates

- [ ] Backend AI client properly configured with GROQ_API_KEY
- [ ] Orchestrator follows stateless flow: Fetch History -> Intent Detection -> MCP Tool Call -> Save & Respond
- [ ] Frontend implements glassmorphism design with smooth animations
- [ ] All MCP tools (add_task, list_tasks, delete_task, update_task, complete_task) work via natural language
- [ ] User data isolation maintained across all operations
- [ ] Error handling and fallback mechanisms implemented
- [ ] Performance targets met (responses under 3 seconds)

## Phase 0: Outline & Research

### Research Tasks

1. **AI Client Configuration**: Verify Groq API integration with OpenAI-compatible SDK
2. **Stateless Architecture**: Research best practices for conversation history management
3. **Glassmorphism Design**: Investigate Tailwind CSS patterns for glass effect
4. **Framer Motion**: Best practices for smooth animations and transitions
5. **MCP Tool Integration**: Patterns for natural language processing with tool calling

### Expected Outcomes

- Confirmed Groq API configuration with base URL and model
- Verified MCP tool calling patterns with function definitions
- Glassmorphism design patterns with Tailwind CSS
- Framer Motion animation patterns for chat interface

## Phase 1: Design & Contracts

### Data Model Design

#### Entities

**Conversation**
- id: Unique identifier for the conversation
- user_id: ID of the user who owns this conversation
- title: Title of the conversation
- created_at: Timestamp when conversation was created
- updated_at: Timestamp when conversation was last updated

**Message**
- id: Unique identifier for the message
- conversation_id: ID of the conversation this message belongs to
- user_id: ID of the user who sent this message
- role: Role of the message sender (user, assistant, system)
- content: Content of the message
- timestamp: Timestamp when message was sent
- message_metadata: Additional metadata about the message (JSON)

**Task**
- id: Unique identifier for the task
- title: Title of the task
- description: Description of the task
- is_completed: Whether the task is completed
- user_id: ID of the user who owns this task
- created_at: Timestamp when task was created
- updated_at: Timestamp when task was last updated

### API Contract Design

#### Backend Endpoints

**POST /api/{user_id}/orchestrate**
- Purpose: Process user message through orchestrator and execute appropriate tools
- Request: OrchestratorRequest with conversation_id, message, and user_id
- Response: OrchestratorResponse with conversation_id, response, tool_calls, and timestamp
- Authentication: JWT token required, user isolation enforced

**POST /api/{user_id}/chat**
- Purpose: Chat endpoint that processes user messages and returns AI responses
- Request: ChatRequest with conversation_id, message, and user_id
- Response: ChatResponse with conversation_id, response, and timestamp
- Authentication: JWT token required, user isolation enforced

#### Frontend Components

**ChatWindow Component**
- Purpose: Glassmorphism chat interface with smooth animations
- Features: Message display, input handling, conversation history
- Dependencies: Framer Motion, Tailwind CSS, Better Auth

**Floating Toggle Button**
- Purpose: Access point for chat interface
- Position: Bottom-right corner of screen
- Animation: Smooth open/close transitions

## Phase 2: Implementation Plan

### Backend Implementation

#### Step 1: Verify AI Client Configuration
- [ ] Confirm GROQ_API_KEY environment variable usage
- [ ] Verify base URL set to "https://api.groq.com/openai/v1"
- [ ] Confirm model set to "llama-3.3-70b-versatile" (updated from current "llama-3.1-70b-versatile")
- [ ] Test basic connectivity to Groq API

#### Step 2: Enhance Orchestrator Logic
- [ ] Implement conversation history fetching from Neon DB
- [ ] Enhance intent classification (Task vs Profile vs General)
- [ ] Coordinate calls to TaskAgent (MCP tools)
- [ ] Ensure all tool responses are saved back to Message table
- [ ] Add fallback mechanisms for API availability

#### Step 3: MCP Tool Integration
- [ ] Implement add_task tool with proper parameters
- [ ] Implement list_tasks tool with status filtering
- [ ] Implement delete_task tool with proper identification
- [ ] Implement update_task tool with parameter validation
- [ ] Implement complete_task tool with status updates

### Frontend Implementation

#### Step 4: Glassmorphism Chat Window
- [ ] Implement backdrop-blur-md and semi-transparent backgrounds
- [ ] Integrate Framer Motion AnimatePresence for transitions
- [ ] Create distinct styling for 'User' and 'AI' message types
- [ ] Implement responsive design for all device sizes

#### Step 5: Floating Toggle Button
- [ ] Position in bottom-right corner of screen
- [ ] Implement smooth open/close animations
- [ ] Ensure accessibility with proper ARIA labels
- [ ] Add hover and tap interaction effects

#### Step 6: Message Display and Interaction
- [ ] Implement message list with proper timestamp display
- [ ] Add loading indicators for AI responses
- [ ] Implement proper error handling in UI
- [ ] Add smooth scrolling to latest message

## Phase 3: Testing & Validation

### Unit Testing
- [ ] Test AI client configuration and connectivity
- [ ] Test orchestrator logic with various inputs
- [ ] Test MCP tool execution with different parameters
- [ ] Test frontend component rendering and interactions

### Integration Testing
- [ ] Test end-to-end conversation flow
- [ ] Verify user data isolation across multiple users
- [ ] Test conversation history persistence
- [ ] Validate tool execution results

### Performance Testing
- [ ] Measure API response times (target: under 3 seconds)
- [ ] Test with varying conversation lengths
- [ ] Validate database query performance
- [ ] Check frontend rendering performance

### User Acceptance Testing
- [ ] Verify glassmorphism UI meets design expectations
- [ ] Test natural language command recognition
- [ ] Validate task management operations
- [ ] Confirm error handling and fallbacks

## Dependencies

### Backend Dependencies
- openai>=1.12.0 (for Groq API compatibility)
- python-dotenv (for environment variable management)
- fastapi (existing)
- sqlmodel (existing)
- neon database connector (existing)

### Frontend Dependencies
- framer-motion (existing)
- tailwindcss (existing)
- lucide-react (existing)
- use-better-auth (existing)

## Risk Assessment

### High-Risk Areas
- API rate limiting from Groq service
- Database performance with growing conversation history
- Natural language processing accuracy

### Mitigation Strategies
- Implement retry logic and fallback mechanisms
- Add database indexing for conversation queries
- Provide clear error messages to users
- Implement conversation history truncation if needed

## Success Criteria Validation

- [ ] Users can initiate chat conversations with a single click on the floating glassmorphism icon within 1 second of page load
- [ ] AI assistant responds to task management commands with average latency under 3 seconds using Groq's fast inference
- [ ] 95% of natural language commands for add_task, list_tasks, delete_task, update_task, and complete_task are correctly interpreted and executed
- [ ] Users can have contextual conversations spanning multiple turns with the AI remembering previous interactions
- [ ] 90% of users successfully complete at least one task management operation through the AI chat interface on their first attempt
- [ ] The glassmorphism chat interface renders properly across 95% of common desktop and mobile browsers