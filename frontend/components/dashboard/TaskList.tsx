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
  // Ensure initialTasks is always an array of valid task objects
  const [tasks, setTasks] = useState<Task[]>(Array.isArray(initialTasks) ? initialTasks : []);

  const handleTaskAdded = (newTask: Task) => {
    setTasks([newTask, ...tasks])
  }

  const handleTaskUpdated = (updatedTask: Task) => {
    setTasks(tasks.map(task => task.id === updatedTask.id ? updatedTask : task))
  }

  const handleTaskDeleted = (deletedTaskId: string) => {
    setTasks(tasks.filter(task => task.id !== deletedTaskId))
  }

  return (
    <div className="space-y-4">
      <AddTask userId={userId} onTaskAdded={handleTaskAdded} />

      {!Array.isArray(tasks) ? (
        <div className="text-center py-12">
          <p className="text-lg font-medium text-gray-900">Error loading tasks</p>
          <p className="mt-1 text-sm text-gray-500">Please refresh the page.</p>
        </div>
      ) : tasks.length === 0 ? (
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
              onUpdate={handleTaskUpdated}
              onDelete={handleTaskDeleted}
            />
          ))}
        </ul>
      )}
    </div>
  )
}