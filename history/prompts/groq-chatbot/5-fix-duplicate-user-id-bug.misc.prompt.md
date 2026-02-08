---
id: 5
title: "Fix duplicate user_id parameter bug"
stage: "misc"
date_iso: "2026-01-18"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "groq-chatbot"
branch: "001-dashboard-task-ui"
user: "user"
command: "I am getting a ValueError: Duplicated param name user_id because the path is becoming /api/{user_id}/{user_id}/chat. Please check main.py and the chat router file, and ensure {user_id} is only defined once in the prefix, not in the individual route path."
labels: ["bug-fix", "routing", "user-id", "duplicate-parameter"]
links:
  spec: "specs/1-groq-chatbot/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - backend/src/api/chat.py
  - backend/src/api/orchestrator.py
tests_yaml: |
  - backend/tests/test_ai_functionality.py
prompt_text: |
  I am getting a ValueError: Duplicated param name user_id because the path is becoming /api/{user_id}/{user_id}/chat. Please check main.py and the chat router file, and ensure {user_id} is only defined once in the prefix, not in the individual route path.
response_text: |
  Fixed the duplicate user_id parameter issue in both API routers:

  - Updated chat router: Changed route from "/{user_id}/chat" to "/chat"
  - Updated orchestrator router: Changed route from "/{user_id}/orchestrate" to "/orchestrate"

  The user_id parameter is now properly provided by the prefix "/api/{user_id}" in main.py, eliminating the duplication that caused the ValueError. Both functions still correctly receive the user_id parameter from the path.
outcome: "Successfully fixed the duplicate parameter error in API routes"
evaluation: "Routes now properly use the prefix parameter without duplication"
---

## Summary

Fixed the duplicate user_id parameter issue in both API routers:

- Updated chat router: Changed route from "/{user_id}/chat" to "/chat"
- Updated orchestrator router: Changed route from "/{user_id}/orchestrate" to "/orchestrate"

The user_id parameter is now properly provided by the prefix "/api/{user_id}" in main.py, eliminating the duplication that caused the ValueError. Both functions still correctly receive the user_id parameter from the path.