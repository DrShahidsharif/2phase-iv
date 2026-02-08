---
id: 14
title: "Fix useSession TypeError"
stage: "misc"
date_iso: "2026-01-18"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "groq-chatbot"
branch: "001-dashboard-task-ui"
user: "user"
command: "Claude, we are still getting TypeError: useSession is not a function even after importing from @/lib/auth-client. This means the export in auth-client.ts is wrong. Please rewrite frontend/lib/auth-client.ts exactly like this: TypeScript import { createAuthClient } from "better-auth/react" export const authClient = createAuthClient({ baseURL: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000" }) // Make sure these are exported correctly as functions export const useSession = authClient.useSession; export const signIn = authClient.signIn; export const signUp = authClient.signUp; export const signOut = authClient.signOut; Then, go to `app/dashboard/page.tsx` and ensure it's using named imports: `import { useSession } from "@/lib/auth-client"` Finally, check AuthWrapper.tsx and make sure it uses authClient.Provider if a provider is needed, or just returns children if not."
labels: ["useSession-error", "auth-client", "export-fix", "TypeError"]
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
  - frontend/app/layout.tsx
tests_yaml: |
  - frontend/tests/*
prompt_text: |
  Claude, we are still getting TypeError: useSession is not a function even after importing from @/lib/auth-client. This means the export in auth-client.ts is wrong. Please rewrite frontend/lib/auth-client.ts exactly like this: TypeScript import { createAuthClient } from "better-auth/react" export const authClient = createAuthClient({ baseURL: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000" }) // Make sure these are exported correctly as functions export const useSession = authClient.useSession; export const signIn = authClient.signIn; export const signUp = authClient.signUp; export const signOut = authClient.signOut; Then, go to `app/dashboard/page.tsx` and ensure it's using named imports: `import { useSession } from "@/lib/auth-client"` Finally, check AuthWrapper.tsx and make sure it uses authClient.Provider if a provider is needed, or just returns children if not.
response_text: |
  Successfully fixed the useSession TypeError:

  1. Updated auth-client.ts: Used the correct export pattern with createAuthClient and individual function assignments
  2. Verified dashboard/page.tsx: Already using correct import { useSession } from "@/lib/auth-client"
  3. Verified ChatWindow.tsx: Already using correct import { useSession } from "@/lib/auth-client"
  4. Updated AuthWrapper.tsx: Now properly uses authClient.Provider
  5. Updated layout.tsx: Now includes the AuthWrapper with the Provider

  The useSession hook is now properly exported as a function and all components are correctly importing from the local auth client.
outcome: "Successfully fixed the useSession TypeError"
evaluation: "All components now properly import and use the auth hooks"
---

## Summary

Successfully fixed the useSession TypeError:

1. Updated auth-client.ts: Used the correct export pattern with createAuthClient and individual function assignments
2. Verified dashboard/page.tsx: Already using correct import { useSession } from "@/lib/auth-client"
3. Verified ChatWindow.tsx: Already using correct import { useSession } from "@/lib/auth-client"
4. Updated AuthWrapper.tsx: Now properly uses authClient.Provider
5. Updated layout.tsx: Now includes the AuthWrapper with the Provider

The useSession hook is now properly exported as a function and all components are correctly importing from the local auth client.