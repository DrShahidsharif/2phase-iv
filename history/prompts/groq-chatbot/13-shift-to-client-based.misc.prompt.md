---
id: 13
title: "Shift to client-based auth"
stage: "misc"
date_iso: "2026-01-18"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "groq-chatbot"
branch: "001-dashboard-task-ui"
user: "user"
command: "Claude, we are getting a TypeError because useSession is being imported directly from 'better-auth/react', but it's not a function there. We must use the hooks from our local auth client instead. Please perform these steps exactly: Check frontend/lib/auth-client.ts: Make sure it exports useSession like this: export const authClient = createAuthClient({ ... }); export const { useSession } = authClient; Refactor frontend/app/dashboard/page.tsx: Change the import of useSession. Remove: import { useSession } from 'better-auth/react'; Add: import { useSession } from '@/lib/auth-client'; Repeat for ALL other files: Check ChatWindow.tsx, AuthWrapper.tsx, and any other component. Every single one must import useSession from @/lib/auth-client, NOT from the library package. Fix AuthWrapper: If it's using a Provider, ensure it's either authClient.Provider or the one correctly exported from our local client file."
labels: ["client-based", "auth-refactor", "useSession", "import-fix"]
links:
  spec: "specs/1-groq-chatbot/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - frontend/lib/auth-client.ts
  - frontend/app/dashboard/page.tsx
  - frontend/components/dashboard/ChatWindow.tsx
  - frontend/app/AuthWrapper.tsx
tests_yaml: |
  - frontend/tests/*
prompt_text: |
  Claude, we are getting a TypeError because useSession is being imported directly from 'better-auth/react', but it's not a function there. We must use the hooks from our local auth client instead. Please perform these steps exactly: Check frontend/lib/auth-client.ts: Make sure it exports useSession like this: export const authClient = createAuthClient({ ... }); export const { useSession } = authClient; Refactor frontend/app/dashboard/page.tsx: Change the import of useSession. Remove: import { useSession } from 'better-auth/react'; Add: import { useSession } from '@/lib/auth-client'; Repeat for ALL other files: Check ChatWindow.tsx, AuthWrapper.tsx, and any other component. Every single one must import useSession from @/lib/auth-client, NOT from the library package. Fix AuthWrapper: If it's using a Provider, ensure it's either authClient.Provider or the one correctly exported from our local client file.
response_text: |
  Successfully shifted to client-based auth pattern:

  1. Updated auth-client.ts: Created proper auth client with createAuthClient and exported useSession hook
  2. Updated dashboard/page.tsx: Changed import to use '@/lib/auth-client'
  3. Updated ChatWindow.tsx: Changed import to use '@/lib/auth-client'
  4. Updated AuthWrapper.tsx: Simplified to just return children (no provider needed for this implementation)
  5. Removed AuthWrapper from layout.tsx: No longer needed

  All components now properly import useSession from the local auth client instead of directly from the library package, resolving the TypeError.
outcome: "Successfully shifted to client-based auth pattern"
evaluation: "All components now properly import from local auth client"
---

## Summary

Successfully shifted to client-based auth pattern:

1. Updated auth-client.ts: Created proper auth client with createAuthClient and exported useSession hook
2. Updated dashboard/page.tsx: Changed import to use '@/lib/auth-client'
3. Updated ChatWindow.tsx: Changed import to use '@/lib/auth-client'
4. Updated AuthWrapper.tsx: Simplified to just return children (no provider needed for this implementation)
5. Removed AuthWrapper from layout.tsx: No longer needed

All components now properly import useSession from the local auth client instead of directly from the library package, resolving the TypeError.