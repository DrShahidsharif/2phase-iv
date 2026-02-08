# Quickstart Guide: Dashboard Task Management UI

## Prerequisites
- Node.js 18+ for frontend (Next.js 16+)
- Better Auth configured in Next.js project
- Existing backend API endpoints for task management
- api-client.js from Spec 2 available for authenticated API calls

## Setup Instructions

### 1. Frontend Installation
```bash
# Navigate to your frontend directory
cd frontend  # or wherever your Next.js app is located

# Install required dependencies if not already installed
npm install next react react-dom
```

### 2. Environment Configuration
Create or update your environment file:

```env
# frontend/.env.local
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-super-secret-key-here-replace-with-secure-value
```

### 3. Component Structure Implementation
Create the following file structure:

```text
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
│       ├── skeletons/
│       └── buttons/
└── lib/
    └── api/
        └── api-client.js
```

### 4. Layout Implementation
Create the dashboard layout with responsive sidebar:

```typescript
// app/dashboard/layout.tsx
'use client'

import { ReactNode } from 'react'
import Sidebar from '@/components/dashboard/Sidebar'

export default function DashboardLayout({
  children,
}: {
  children: ReactNode
}) {
  return (
    <div className="flex h-screen bg-gray-50">
      <Sidebar />
      <main className="flex-1 overflow-x-hidden overflow-y-auto bg-gray-50">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {children}
        </div>
      </main>
    </div>
  )
}
```

### 5. Server Component for Data Fetching
Create TaskContainer as a Server Component:

```typescript
// components/dashboard/TaskContainer.tsx
import { taskApi } from '@/lib/api/api-client'
import TaskList from './TaskList'
import { cookies } from 'next/headers'

interface Task {
  id: string
  title: string
  description?: string
  is_completed: boolean
  user_id: string
  created_at: string
  updated_at: string
}

export default async function TaskContainer({ userId }: { userId: string }) {
  const tasks = await taskApi.getTasks(userId)

  return <TaskList tasks={tasks} userId={userId} />
}
```

### 6. Client Component for Interactivity
Create TaskList as a Client Component:

```typescript
// components/dashboard/TaskList.tsx
'use client'

import { useState } from 'react'
import TaskItem from './TaskItem'
import AddTask from './AddTask'

interface Task {
  id: string
  title: string
  description?: string
  is_completed: boolean
  user_id: string
  created_at: string
  updated_at: string
}

export default function TaskList({ tasks: initialTasks, userId }: { tasks: Task[], userId: string }) {
  const [tasks, setTasks] = useState(initialTasks)

  return (
    <div className="space-y-4">
      <AddTask userId={userId} onTaskAdded={(newTask) => setTasks([newTask, ...tasks])} />

      {tasks.length === 0 ? (
        <div className="text-center py-12">
          <h3 className="text-lg font-medium text-gray-900">No tasks yet</h3>
          <p className="mt-1 text-sm text-gray-500">Get started by adding a new task.</p>
        </div>
      ) : (
        <ul className="divide-y divide-gray-200">
          {tasks.map((task) => (
            <TaskItem
              key={task.id}
              task={task}
              onUpdate={(updatedTask) => {
                setTasks(tasks.map(t => t.id === updatedTask.id ? updatedTask : t))
              }}
              onDelete={(deletedTaskId) => {
                setTasks(tasks.filter(t => t.id !== deletedTaskId))
              }}
            />
          ))}
        </ul>
      )}
    </div>
  )
}
```

### 7. Interactive Task Item Component
Create TaskItem with useOptimistic for immediate feedback:

```typescript
// components/dashboard/TaskItem.tsx
'use client'

import { useState } from 'react'
import { taskApi } from '@/lib/api/api-client'

interface Task {
  id: string
  title: string
  description?: string
  is_completed: boolean
  user_id: string
  created_at: string
  updated_at: string
}

export default function TaskItem({ task, onUpdate, onDelete }: {
  task: Task,
  onUpdate: (updatedTask: Task) => void,
  onDelete: (taskId: string) => void
}) {
  const [optimisticCompleted, setOptimisticCompleted] = useState(task.is_completed)
  const [showDeleteConfirm, setShowDeleteConfirm] = useState(false)

  const toggleCompletion = async () => {
    // Optimistic update
    const newCompletedStatus = !optimisticCompleted
    setOptimisticCompleted(newCompletedStatus)

    try {
      const updatedTask = await taskApi.toggleTaskCompletion(task.user_id, task.id)
      onUpdate(updatedTask)
    } catch (error) {
      // Revert optimistic update on error
      setOptimisticCompleted(!newCompletedStatus)
      console.error('Failed to update task:', error)
    }
  }

  const handleDelete = async () => {
    try {
      await taskApi.deleteTask(task.user_id, task.id)
      onDelete(task.id)
      setShowDeleteConfirm(false)
    } catch (error) {
      console.error('Failed to delete task:', error)
    }
  }

  return (
    <li className="py-4 flex items-center justify-between">
      <div className="flex items-center">
        <input
          type="checkbox"
          checked={optimisticCompleted}
          onChange={toggleCompletion}
          className="h-4 w-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
        />
        <span className={`ml-3 ${optimisticCompleted ? 'line-through text-gray-500' : 'text-gray-900'}`}>
          {task.title}
        </span>
      </div>
      <div className="relative">
        <button
          onClick={() => setShowDeleteConfirm(!showDeleteConfirm)}
          className="text-red-600 hover:text-red-900"
        >
          Delete
        </button>

        {showDeleteConfirm && (
          <div className="absolute right-0 mt-2 py-2 w-32 bg-white border border-gray-200 rounded-md shadow-lg z-10">
            <button
              onClick={handleDelete}
              className="block w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-red-50"
            >
              Confirm Delete
            </button>
          </div>
        )}
      </div>
    </li>
  )
}
```

### 8. Add Task Form Component
Create AddTask form with proper API integration:

```typescript
// components/dashboard/AddTask.tsx
'use client'

import { useState } from 'react'
import { taskApi } from '@/lib/api/api-client'

export default function AddTask({ userId, onTaskAdded }: {
  userId: string,
  onTaskAdded: (task: any) => void
}) {
  const [inputValue, setInputValue] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!inputValue.trim()) return

    setIsSubmitting(true)

    try {
      const newTask = await taskApi.createTask(userId, {
        title: inputValue,
        description: '',
        is_completed: false
      })

      onTaskAdded(newTask)
      setInputValue('')
    } catch (error) {
      console.error('Failed to create task:', error)
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mb-6">
      <div className="flex">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Add a new task..."
          className="flex-1 min-w-0 block w-full px-3 py-2 rounded-l-md border border-gray-300 shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
          disabled={isSubmitting}
        />
        <button
          type="submit"
          disabled={isSubmitting || !inputValue.trim()}
          className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-r-md text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50"
        >
          {isSubmitting ? 'Adding...' : 'Add'}
        </button>
      </div>
    </form>
  )
}
```

### 9. Loading State Implementation
Create skeleton loader for dashboard:

```typescript
// app/dashboard/loading.tsx
import { Fragment } from 'react'

export default function DashboardLoading() {
  return (
    <div className="animate-pulse space-y-4">
      {/* Add task form skeleton */}
      <div className="h-10 bg-gray-200 rounded-md"></div>

      {/* Task list skeleton */}
      {[...Array(5)].map((_, idx) => (
        <Fragment key={idx}>
          <div className="flex items-center space-x-4">
            <div className="h-5 w-5 bg-gray-200 rounded"></div>
            <div className="h-5 bg-gray-200 rounded flex-1"></div>
            <div className="h-8 w-16 bg-gray-200 rounded-md"></div>
          </div>
        </Fragment>
      ))}
    </div>
  )
}
```

## Running the Dashboard

### 1. Start the Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### 2. Start the Frontend
```bash
cd frontend
npm run dev
```

### 3. Access the Dashboard
Navigate to `http://localhost:3000/dashboard` to access the task management dashboard.

## Testing Multi-User Isolation
1. Log in as User A
2. Create a task
3. Log out
4. Log in as User B
5. Verify the task list is empty (ensuring user data isolation)