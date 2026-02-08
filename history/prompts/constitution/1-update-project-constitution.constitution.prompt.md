---
id: 1
title: Update Project Constitution
stage: constitution
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: '/sp.constitution'
labels: [constitution,spec-driven-development,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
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

Created a comprehensive constitution file for the Todo Full-Stack Web Application project based on the provided requirements. The constitution includes six core principles covering Spec-Driven Development, RESTful Standards, Type Safety, Security-First Architecture, Full-Stack Integration, and Multi-Tenancy by Design. It also defines technology stack requirements and development workflow guidelines.

## Outcome

- ✅ Impact: Updated project constitution with 6 core principles and clear guidelines
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Will proceed with creating specs for Backend API, Authentication, and Frontend
- 🧠 Reflection: Constitution properly captures all key requirements from the project description

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): not applicable
- Prompt variant (if applicable): not applicable
- Next experiment (smallest change to try): create first spec for Backend API