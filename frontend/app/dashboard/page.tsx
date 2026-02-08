'use client';

import { useEffect, useState, useRef } from 'react';
import { useSession } from '@/lib/auth-client';
import TaskContainer, { TaskContainerHandle } from '@/components/dashboard/TaskContainer';
import ChatWindow from '@/components/dashboard/ChatWindow';

export default function DashboardPage() {
  const sessionData = useSession();
  const [userId, setUserId] = useState<string | null>(null);
  const taskContainerRef = useRef<TaskContainerHandle>(null);

  useEffect(() => {
    if (sessionData.data?.user?.id) {
      setUserId(sessionData.data.user.id);
    }
  }, [sessionData]);

  if (sessionData.isPending) {
    return (
      <div className="flex justify-center items-center h-screen">
        <p>Loading...</p>
      </div>
    );
  }

  if (!userId) {
    return (
      <div className="flex flex-col items-center justify-center h-screen">
        <p className="text-lg mb-4">Please sign in to view your dashboard</p>
        <button
          onClick={() => { window.location.href = '/login'; }}
          className="px-6 py-3 bg-blue-600 text-white rounded-lg shadow-sm hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-all duration-200"
        >
          Sign In
        </button>
      </div>
    );
  }

  const handleTaskAdded = () => {
    // Refresh the task list when a task is added via chat
    if (taskContainerRef.current) {
      taskContainerRef.current.refreshTasks();
    }
  };

  return (
    <div className="relative">
      <h1 className="text-2xl font-bold mb-6">My Tasks</h1>
      <TaskContainer ref={taskContainerRef} userId={userId} />
      <ChatWindow onTaskAdded={handleTaskAdded} />
    </div>
  )
}