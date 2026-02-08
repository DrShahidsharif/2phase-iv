'use client';

import { useState, useEffect, forwardRef, useImperativeHandle } from 'react';
import { taskApi } from '@/lib/api/api-client';
import TaskList from './TaskList';

interface Task {
  id: string;
  title: string;
  description?: string;
  is_completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

export interface TaskContainerHandle {
  refreshTasks: () => void;
}

const TaskContainer = forwardRef<TaskContainerHandle, { userId: string }>(({ userId }, ref) => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      console.log('Fetching tasks for user:', userId);
      const fetchedTasks = await taskApi.getTasks(userId);
      console.log('Fetched tasks result:', fetchedTasks);

      // Safety check: ensure fetchedTasks is an array of valid task objects before setting
      if (!Array.isArray(fetchedTasks)) {
        console.error('Expected tasks to be an array but got:', typeof fetchedTasks, fetchedTasks);
        setTasks([]);
      } else {
        // Validate that each item in the array is a proper task object
        const validTasks = fetchedTasks.filter(task =>
          task &&
          typeof task === 'object' &&
          typeof task.id === 'string' &&
          typeof task.title === 'string'
        );

        if (validTasks.length !== fetchedTasks.length) {
          console.warn(`Filtered out ${fetchedTasks.length - validTasks.length} invalid task objects`);
        }

        console.log('Setting tasks:', validTasks);
        setTasks(validTasks);
      }
    } catch (err) {
      console.error('Error fetching tasks:', err);
      if (err instanceof Error) {
        setError('Failed to load tasks: ' + err.message);
      } else {
        setError('Failed to load tasks: ' + String(err));
      }
    } finally {
      setLoading(false);
    }
  };

  // Expose refreshTasks method to parent components
  useImperativeHandle(ref, () => ({
    refreshTasks: () => {
      if (userId) {
        fetchTasks();
      }
    }
  }));

  useEffect(() => {
    if (userId) {
      fetchTasks();
    }
  }, [userId]);

  if (loading) {
    return <div>Loading tasks...</div>;
  }

  if (error) {
    return <div>Error loading tasks: {error}</div>;
  }

  return <TaskList tasks={tasks} userId={userId} />;
});

export default TaskContainer;