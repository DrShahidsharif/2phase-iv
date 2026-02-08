---
id: 7
title: Auth JWT Integration Spec
stage: spec
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: auth-jwt-integration
branch: auth-jwt-integration
user: user
command: '/sp.specify'
labels: [spec,authentication,jwt,better-auth]
links:
  spec: specs/auth-jwt-integration/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/auth-jwt-integration/spec.md
  - specs/auth-jwt-integration/plan.md
  - specs/auth-jwt-integration/checklists/requirements.md
tests:
  - none
---

## Prompt

Better Auth & JWT Integration

Target audience: Security-focused developers
Focus: Implementing a secure handshake between Next.js (Better Auth) and FastAPI.

Success criteria:
- Better Auth configured in Next.js with the `jwt` plugin enabled.
- FastAPI "Auth Middleware" (or Dependency) created to intercept headers.
- Successful extraction of `user_id` from the JWT payload on the backend.
- Logic implemented to verify that `JWT.sub` (user_id) matches the `{user_id}` in the URL.

Constraints:
- Use `PyJWT` or `python-jose` for backend token decoding.
- Environment variable `BETTER_AUTH_SECRET` must be identical in both services.
- JWT must be passed in the `Authorization: Bearer <token>` format.

Not building:
- User Profile UI pages (Spec 3).
- Task management UI (Spec 3).
- Password reset email flows.

## Response snapshot

Created a comprehensive specification for the Better Auth & JWT Integration feature. The spec includes three user stories covering secure API authentication, user identity verification, and token lifecycle management. It defines 8 functional requirements covering JWT validation, user identity verification, and security measures. Success criteria include measurable outcomes for token validation accuracy, user data isolation, and performance targets.

## Outcome

- ✅ Impact: Complete auth integration spec with security requirements
- 🧪 Tests: none
- 📁 Files: spec.md, plan.md, and requirements checklist created
- 🔁 Next prompts: Ready to generate tasks from spec
- 🧠 Reflection: Spec properly captures security requirements and token validation

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): not applicable
- Prompt variant (if applicable): not applicable
- Next experiment (smallest change to try): generate tasks from spec