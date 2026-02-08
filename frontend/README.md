# Task Dashboard Frontend

This is the frontend for the Task Dashboard application built with Next.js 16+ using the App Router.

## Features

- Responsive dashboard layout with sidebar
- Task management (create, update, delete)
- User authentication with Better Auth
- Optimistic UI updates
- Loading states and skeleton screens
- Empty state handling

## Project Structure

```
frontend/
├── app/
│   ├── dashboard/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── loading.tsx
│   └── globals.css
├── components/
│   ├── dashboard/
│   │   ├── Sidebar.tsx
│   │   ├── TaskContainer.tsx
│   │   ├── TaskList.tsx
│   │   ├── TaskItem.tsx
│   │   └── AddTask.tsx
│   └── ui/
│       └── skeletons/
│           └── TaskSkeleton.tsx
└── lib/
    └── api/
        └── api-client.js
```

## Setup

1. Install dependencies:
   ```bash
   npm install next react react-dom
   ```

2. Set environment variables:
   ```bash
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

## API Integration

The frontend integrates with the backend API through `api-client.js` which handles:
- Authentication via JWT tokens
- All task operations (CRUD)
- Proper error handling

## Key Components

- `TaskContainer`: Server component that fetches tasks for the user
- `TaskList`: Client component that manages the list of tasks
- `TaskItem`: Individual task component with completion toggle and delete
- `AddTask`: Form component for creating new tasks
- `Sidebar`: Navigation and user profile information