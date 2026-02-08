---
id: 2
title: Create Three Project Specs
stage: spec
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-app
branch: master
user: user
command: '/sp.specify'
labels: [spec,backend,authentication,frontend,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - specs/backend-api/spec.md
  - specs/backend-api/plan.md
  - specs/auth-system/spec.md
  - specs/auth-system/plan.md
  - specs/frontend-interface/spec.md
  - specs/frontend-interface/plan.md
tests:
  - none
---

## Prompt

i am building hackathon phase-2 now i give the project details your first task is divide the project into three specs then i give the sp.constitution file reference prompt and your task is generate sp.constitution file prompt after that i will give you sp.specify prompt your task is generate sp.specify prompt and also i give you reference prompt and than i also generate plan prompt repeat this loop until three specs are complete

here is reference /sp.constitution file prompt:

"""
/sp.constitution

Project: Research paper on AI-native software development

Core principles:
- Accuracy through primary source verification
- Clarity for academic audience (computer science background)
- Reproducibility (all claims cited and traceable)
- Rigor (peer-reviewed sources preferred)

Key standards:
- All factual claims must be traceable to sources
- Citation format: APA style
- Source types: minimum 50% peer-reviewed articles
- Plagiarism check: 0% tolerance before submission
- Writing clarity: Flesch-Kincaid grade 10-12

Constraints:
- Word count: 5,000-7,000 words
- Minimum 15 sources
- Format: PDF with embedded citations

Success criteria:
- All claims verified against sources
- Zero plagiarism detected
- Passes fact-checking review
"""

hee is project details:
"""
Todo Full-Stack Web Application
Basic Level Functionality
Objective: Using Claude Code and Spec-Kit Plus transform the console app into a modern
multi-user web application with persistent storage.
💡Development Approach: Use the Agentic Dev Stack workflow: Write spec → Generate
plan → Break into tasks → Implement via Claude Code. No manual coding allowed. We will
review the process, prompts, and iterations to judge each phase and project.
Requirements
• Implement all 5 Basic Level features as a web application
• Create RESTful API endpoints
• Build responsive frontend interface
• Store data in Neon Serverless PostgreSQL database
• Authentication – Implement user signup/signin using Better Auth
Technology Stack
Layer Technology
Frontend Next.js 16+ (App Router)
Backend Python FastAPI
ORM SQLModel
Database Neon Serverless PostgreSQL
Spec-Driven
Authentication Better Auth
API Endpoints
Method Endpoint Description
GET /api/{user_id}/tasks List all tasks
POST /api/{user_id}/tasks Create a new task
GET /api/{user_id}/tasks/{id} Get task details
PUT /api/{user_id}/tasks/{id} Update a task
DELETE /api/{user_id}tasks/{id} Delete a task
PATCH /api/{user_id}tasks/{id}/complete Toggle completion
Securing the REST API
Better Auth + FastAPI Integration
The Challenge
Better Auth is a JavaScript/TypeScript authentication library that runs on your Next.js
frontend. However, your FastAPI backend is a separate Python service that needs to verify
which user is making API requests.
The Solution: JWT Tokens
Page 7 of 47
Hackathon II: Spec-Driven Development
Better Auth can be configured to issue JWT (JSON Web Token) tokens when users log in.
These tokens are self-contained credentials that include user information and can be verified
by any service that knows the secret key.
How It Works
● User logs in on Frontend → Better Auth creates a session and issues a JWT token
● Frontend makes API call → Includes the JWT token in the Authorization: Bearer
<token> header
● Backend receives request → Extracts token from header, verifies signature using
shared secret
● Backend identifies user → Decodes token to get user ID, email, etc. and matches it
with the user ID in the URL
● Backend filters data → Returns only tasks belonging to that user
What Needs to Change
Component Changes Required
Better Auth Config Enable JWT plugin to issue tokens
Frontend API Client Attach JWT token to every API request header
FastAPI Backend Add middleware to verify JWT and extract user
API Routes Filter all queries by the authenticated user's ID
The Shared Secret
Both frontend (Better Auth) and backend (FastAPI) must use the same secret key for JWT
signing and verification. This is typically set via environment variable
BETTER_AUTH_SECRET in both services.
Security Benefits
Benefit Description
User Isolation Each user only sees their own tasks
Stateless Auth Backend doesn't need to call frontend to verify users
Token Expiry JWTs expire automatically (e.g., after 7 days)
No Shared DB Session Frontend and backend can verify auth independently
API Behavior Change
After Auth:
All endpoints require valid JWT token
Requests without token receive 401 Unauthorized
Each user only sees/modifies their own tasks
Task ownership is enforced on every operation
"""

## Response snapshot

Successfully divided the Todo Full-Stack Web Application project into three comprehensive specs with corresponding plans:

1. Backend API & Database spec and plan - covers RESTful API endpoints with SQLModel ORM and Neon PostgreSQL database
2. Authentication System spec and plan - covers Better Auth integration with JWT tokens for secure user authentication
3. Frontend Interface spec and plan - covers responsive UI with Next.js App Router for task management

Each spec includes user stories, requirements, and success criteria. Each plan includes technical context, project structure, and constitution compliance checks.

## Outcome

- ✅ Impact: Created 3 complete specs with plans covering all project requirements
- 🧪 Tests: none
- 📁 Files: 6 spec/plan files created in respective directories
- 🔁 Next prompts: Ready to proceed with task generation and implementation
- 🧠 Reflection: Successfully decomposed complex full-stack project into manageable, focused specs

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): not applicable
- Prompt variant (if applicable): not applicable
- Next experiment (smallest change to try): generate tasks from specs