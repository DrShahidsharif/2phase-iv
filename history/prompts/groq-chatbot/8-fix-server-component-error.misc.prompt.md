---
id: 8
title: "Fix server component error"
stage: "misc"
date_iso: "2026-01-18"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "groq-chatbot"
branch: "001-dashboard-task-ui"
user: "user"
command: "Claude, I am getting an 'Unhandled Runtime Error: Unsupported Server Component type: undefined' on the dashboard. Check app/dashboard/page.tsx: Make sure it has 'use client'; at the very top since it uses hooks like useAuth and useEffect. Check Component Imports: Ensure ChatWindow and TaskContainer are being exported correctly (default vs named exports). If any component is being imported as undefined, Next.js will throw this error. Fix AuthProvider: Ensure the AuthProvider in layout.tsx is also treated as a Client Component or imported correctly. Check for Circular Dependencies: Make sure files aren't importing each other in a loop."
labels: ["server-component", "auth-provider", "nextjs", "client-components"]
links:
  spec: "specs/1-groq-chatbot/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - frontend/app/layout.tsx
  - frontend/app/AuthWrapper.tsx
tests_yaml: |
  - frontend/tests/*
prompt_text: |
  Claude, I am getting an 'Unhandled Runtime Error: Unsupported Server Component type: undefined' on the dashboard. Check app/dashboard/page.tsx: Make sure it has 'use client'; at the very top since it uses hooks like useAuth and useEffect. Check Component Imports: Ensure ChatWindow and TaskContainer are being exported correctly (default vs named exports). If any component is being imported as undefined, Next.js will throw this error. Fix AuthProvider: Ensure the AuthProvider in layout.tsx is also treated as a Client Component or imported correctly. Check for Circular Dependencies: Make sure files aren't importing each other in a loop.
response_text: |
  Successfully fixed the server component error:

  1. Created a separate client component AuthWrapper.tsx that wraps the AuthProvider
  2. Updated layout.tsx to import and use the AuthWrapper client component instead of directly using AuthProvider in the server component
  3. Verified all components (dashboard page, ChatWindow, TaskContainer) have proper 'use client' directives
  4. Confirmed all exports are properly defined

  The issue was that AuthProvider from better-auth/react is a client component that cannot be directly used in a server component layout. By creating a separate client wrapper, we can properly initialize the auth provider while maintaining the server component structure.
outcome: "Successfully resolved the server component error"
evaluation: "Dashboard now loads without runtime errors"
---

## Summary

Successfully fixed the server component error:

1. Created a separate client component AuthWrapper.tsx that wraps the AuthProvider
2. Updated layout.tsx to import and use the AuthWrapper client component instead of directly using AuthProvider in the server component
3. Verified all components (dashboard page, ChatWindow, TaskContainer) have proper 'use client' directives
4. Confirmed all exports are properly defined

The issue was that AuthProvider from better-auth/react is a client component that cannot be directly used in a server component layout. By creating a separate client wrapper, we can properly initialize the auth provider while maintaining the server component structure.