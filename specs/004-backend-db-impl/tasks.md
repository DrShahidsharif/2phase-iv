# Implementation Tasks: Backend Database Implementation

## Feature Overview
- **Feature**: Backend Database Implementation
- **Branch**: 004-backend-db-impl
- **Priority Order**: US1 (P1) → US2 (P1) → US3 (P1)
- **MVP Scope**: US1 (FastAPI Task Management Server) - Provides all 6 endpoints with basic functionality

## Dependencies
- **User Story 1 (US1) depends on**: None (standalone)
- **User Story 2 (US2) depends on**: US1 (needs endpoints to test persistence)
- **User Story 3 (US3) depends on**: US1, US2 (data isolation requires both endpoints and persistence)

## Parallel Execution Examples
- **US1 Phase**: T001-T004 can run in parallel (project setup), T007-T010 can run in parallel (individual endpoints)
- **US2 Phase**: T013-T014 can run in parallel (database connection and models)
- **US3 Phase**: T017-T018 can run in parallel (validation logic across endpoints)

## Implementation Strategy
1. **MVP First**: Complete US1 with basic 6 endpoints, minimal validation
2. **Incremental Delivery**: Add database persistence (US2), then security (US3)
3. **Cross-Cutting**: Apply formatting, documentation, and testing at each stage

---

## Phase 1: Setup Tasks

### Goal
Initialize project structure and install dependencies per implementation plan.

### Independent Test
Project directory contains all required files and dependencies can be installed successfully.

### Tasks
- [X] T001 Create backend directory structure per plan: `backend/src/{models,database,api}`, `backend/tests/unit`, `backend/requirements.txt`, `backend/.env.example`
- [X] T002 [P] Install FastAPI dependency in requirements.txt: `fastapi==0.104.1`
- [X] T003 [P] Install Uvicorn dependency in requirements.txt: `uvicorn[standard]==0.24.0`
- [X] T004 [P] Install SQLModel dependency in requirements.txt: `sqlmodel==0.0.16`
- [X] T005 [P] Install PostgreSQL driver dependency in requirements.txt: `psycopg2-binary==2.9.9`
- [X] T006 [P] Install python-dotenv dependency in requirements.txt: `python-dotenv==1.0.0`
- [X] T007 Create .env.example file with DATABASE_URL placeholder

---

## Phase 2: Foundational Tasks

### Goal
Establish foundational components that all user stories depend on: database connection, models, and main application structure.

### Independent Test
Database connection can be established and models can be imported without errors.

### Tasks
- [X] T008 Create backend/src/database/connection.py with async engine and session setup
- [X] T009 Create backend/src/models/task.py with Task SQLModel per data model
- [X] T010 [P] Create backend/src/models/user.py with User SQLModel per data model
- [X] T011 Create backend/src/config.py for environment variable loading
- [X] T012 Create backend/src/main.py with FastAPI app initialization

---

## Phase 3: User Story 1 - FastAPI Task Management Server

### Goal
Implement all 6 required REST endpoints to perform complete CRUD operations on tasks with proper user isolation.

### Independent Test
Direct API calls to each endpoint (GET, POST, PUT, DELETE, PATCH) return proper responses with user-specific data isolation.

### Acceptance Scenarios
1. Given a valid user_id and task data, When I make a POST request to `/api/{user_id}/tasks`, Then a new task is created and returned with 201 status
2. Given a valid user_id, When I make a GET request to `/api/{user_id}/tasks`, Then all tasks for that user are returned with 200 status

### Tasks
- [X] T013 Create backend/src/api/tasks.py with basic endpoint structure
- [X] T014 [P] [US1] Implement GET /api/{user_id}/tasks endpoint returning mock data
- [X] T015 [P] [US1] Implement POST /api/{user_id}/tasks endpoint returning mock data
- [X] T016 [P] [US1] Implement GET /api/{user_id}/tasks/{id} endpoint returning mock data
- [X] T017 [P] [US1] Implement PUT /api/{user_id}/tasks/{id} endpoint returning mock data
- [X] T018 [P] [US1] Implement DELETE /api/{user_id}/tasks/{id} endpoint returning mock data
- [X] T019 [P] [US1] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint returning mock data
- [X] T020 [US1] Integrate API endpoints with main FastAPI app
- [X] T021 [US1] Add request/response models for all endpoints using Pydantic
- [X] T022 [US1] Add basic validation to ensure title is not empty in request models

---

## Phase 4: User Story 2 - Neon PostgreSQL Integration

### Goal
Connect the application to Neon Serverless PostgreSQL using SQLModel for reliable task persistence with scalable database infrastructure.

### Independent Test
Tasks created through API persist in the database after server restart, and user isolation is maintained.

### Acceptance Scenarios
1. Given the server connects to Neon PostgreSQL, When tasks are created, updated, or deleted, Then changes are persisted in the database
2. Given user A creates tasks, When user B requests their tasks, Then user B only sees their own tasks (data isolation)

### Tasks
- [X] T023 [US2] Connect database connection module to actual Neon PostgreSQL using environment variables
- [X] T024 [US2] Update Task model to properly map to database table with constraints
- [X] T025 [US2] Create database initialization function to create tables
- [X] T026 [P] [US2] Update GET /api/{user_id}/tasks endpoint to fetch from database
- [X] T027 [P] [US2] Update POST /api/{user_id}/tasks endpoint to save to database
- [X] T028 [P] [US2] Update GET /api/{user_id}/tasks/{id} endpoint to fetch from database
- [X] T029 [P] [US2] Update PUT /api/{user_id}/tasks/{id} endpoint to update in database
- [X] T030 [P] [US2] Update DELETE /api/{user_id}/tasks/{id} endpoint to delete from database
- [X] T031 [P] [US2] Update PATCH /api/{user_id}/tasks/{id}/complete endpoint to update in database
- [X] T032 [US2] Add database session dependency injection to endpoints

---

## Phase 5: User Story 3 - Multi-User Data Isolation

### Goal
Ensure tasks are completely isolated between users so no user can access, modify, or view another user's tasks.

### Independent Test
Creating tasks under different user IDs confirms each user only sees their own tasks through all API endpoints.

### Acceptance Scenarios
1. Given user A has tasks, When user B makes requests to any endpoint with user A's ID, Then user B receives forbidden response (403) or empty results
2. Given user A and B both have tasks, When each makes requests to their own endpoints, Then they only see their own tasks

### Tasks
- [X] T033 [US3] Add user_id validation middleware to ensure requests can only access user's own data
- [X] T034 [US3] Update all GET endpoints to filter by user_id in database queries
- [X] T035 [US3] Update PUT endpoint to verify task belongs to requesting user
- [X] T036 [US3] Update DELETE endpoint to verify task belongs to requesting user
- [X] T037 [US3] Update PATCH endpoint to verify task belongs to requesting user
- [X] T038 [US3] Add proper 403 Forbidden responses when user tries to access another user's data
- [X] T039 [US3] Add comprehensive tests to verify data isolation between users

---

## Phase 6: Polish & Cross-Cutting Concerns

### Goal
Apply final touches including code formatting, documentation, and additional validation.

### Independent Test
All code follows Black/Ruff formatting standards and API documentation is available at /docs.

### Tasks
- [X] T040 Format all Python code using Black to meet specified constraints
- [X] T041 Update docstrings for all endpoints with proper API documentation
- [X] T042 Add comprehensive error handling with appropriate HTTP status codes
- [X] T043 Add validation to ensure user_id in URL matches authenticated user context
- [X] T044 Add logging for debugging and monitoring purposes
- [X] T045 Add input sanitization to prevent injection attacks
- [X] T046 Add rate limiting to prevent abuse of API endpoints
- [X] T047 Update swagger UI configuration for better API documentation
- [X] T048 Add startup/shutdown events for database connection management
- [X] T049 Add comprehensive validation for all input fields per data model