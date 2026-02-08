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

export default function TaskItem({
  task,
  onUpdate,
  onDelete
}: {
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
    <li className="py-4 flex items-center justify-between transition-all duration-200 hover:bg-gray-50">
      <div className="flex items-center">
        <input
          type="checkbox"
          checked={optimisticCompleted}
          onChange={toggleCompletion}
          className="h-4 w-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500 cursor-pointer"
        />
        <span className={`ml-3 transition-all duration-200 ${optimisticCompleted ? 'line-through text-gray-500' : 'text-gray-900'}`}>
          {task.title}
        </span>
      </div>
      <div className="relative">
        <button
          onClick={() => setShowDeleteConfirm(!showDeleteConfirm)}
          className="text-red-600 hover:text-red-900 transition-colors duration-200 px-2 py-1 rounded hover:bg-red-50"
        >
          Delete
        </button>

        {showDeleteConfirm && (
          <div className="absolute right-0 mt-2 py-2 w-32 bg-white border border-gray-200 rounded-md shadow-lg z-10 transition-opacity duration-200">
            <button
              onClick={handleDelete}
              className="block w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-red-50 transition-colors duration-200"
            >
              Confirm Delete
            </button>
          </div>
        )}
      </div>
    </li>
  )
}