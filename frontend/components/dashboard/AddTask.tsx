'use client'

import { useState } from 'react'
import { Plus } from 'lucide-react'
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

export default function AddTask({ userId, onTaskAdded }: { userId: string, onTaskAdded: (task: Task) => void }) {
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

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !isSubmitting) {
      e.preventDefault()
      if (inputValue.trim()) {
        handleSubmit(e as unknown as React.FormEvent)
      }
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mb-6">
      <div className="flex gap-2">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Enter task title..."
          className="flex-1 px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all duration-200"
          disabled={isSubmitting}
        />
        <button
          type="submit"
          disabled={isSubmitting || !inputValue.trim()}
          className="px-4 py-2 bg-blue-600 text-white rounded-lg shadow-sm hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 flex items-center gap-2"
        >
          {isSubmitting ? (
            <span className="h-4 w-4 border-2 border-white border-t-transparent rounded-full animate-spin"></span>
          ) : (
            <>
              <Plus size={18} />
              <span>Add</span>
            </>
          )}
        </button>
      </div>
    </form>
  )
}