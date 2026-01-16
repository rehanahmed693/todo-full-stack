// frontend/hooks/useTasks.ts
// Custom hook for managing tasks

import { useState, useEffect } from 'react';
import { Task } from '../lib/types';
import { taskService } from '../lib/tasks';
import { useAuth } from './useAuth';
import { useNotification } from '../contexts/NotificationContext';

export const useTasks = () => {
  const { token, user } = useAuth();  // Get user from auth context
  const { addNotification } = useNotification();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [creating, setCreating] = useState<boolean>(false);
  const [updating, setUpdating] = useState<boolean>(false);
  const [deleting, setDeleting] = useState<boolean>(false);

  // Fetch tasks from the API
  const fetchTasks = async () => {
    if (!token || !user?.id) {
      setError('No authentication token or user ID available');
      setLoading(false);
      return;
    }

    try {
      setLoading(true);
      setError(null);

      const fetchedTasks = await taskService.getUserTasks(user.id, token);
      setTasks(fetchedTasks);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err); // Add logging for debugging
    } finally {
      setLoading(false);
    }
  };

  // Create a new task
  const createTask = async (taskData: Omit<Task, 'id' | 'user_id' | 'created_at' | 'updated_at'>) => {
    if (!token || !user?.id) {
      const errorMsg = 'No authentication token or user ID available';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Creation Failed',
        message: errorMsg
      });
      return null;
    }

    try {
      setCreating(true);
      setError(null);

      const newTask = await taskService.createTask(user.id, taskData, token);
      setTasks([...tasks, newTask]);

      addNotification({
        type: 'success',
        title: 'Task Created',
        message: `Task "${newTask.title}" has been created successfully`
      });

      return newTask;
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Failed to create task';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Creation Failed',
        message: errorMsg
      });
      return null;
    } finally {
      setCreating(false);
    }
  };

  // Update an existing task
  const updateTask = async (id: string, taskData: Partial<Omit<Task, 'id' | 'user_id' | 'created_at' | 'updated_at'>>) => {
    if (!token || !user?.id) {
      const errorMsg = 'No authentication token or user ID available';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Update Failed',
        message: errorMsg
      });
      return null;
    }

    try {
      setUpdating(true);
      setError(null);

      const updatedTask = await taskService.updateTask(user.id, id, taskData, token);
      setTasks(tasks.map(task => task.id === id ? updatedTask : task));

      addNotification({
        type: 'success',
        title: 'Task Updated',
        message: `Task "${updatedTask.title}" has been updated successfully`
      });

      return updatedTask;
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Failed to update task';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Update Failed',
        message: errorMsg
      });
      return null;
    } finally {
      setUpdating(false);
    }
  };

  // Delete a task
  const deleteTask = async (id: string) => {
    if (!token || !user?.id) {
      const errorMsg = 'No authentication token or user ID available';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Deletion Failed',
        message: errorMsg
      });
      return false;
    }

    try {
      setDeleting(true);
      setError(null);

      const taskToDelete = tasks.find(task => task.id === id);
      await taskService.deleteTask(user.id, id, token);
      setTasks(tasks.filter(task => task.id !== id));

      addNotification({
        type: 'success',
        title: 'Task Deleted',
        message: `Task "${taskToDelete?.title || 'Unknown'}" has been deleted successfully`
      });

      return true;
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Failed to delete task';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Task Deletion Failed',
        message: errorMsg
      });
      return false;
    } finally {
      setDeleting(false);
    }
  };

  // Toggle task completion status
  const toggleTaskCompletion = async (id: string) => {
    if (!token || !user?.id) {
      const errorMsg = 'No authentication token or user ID available';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Toggle Completion Failed',
        message: errorMsg
      });
      return null;
    }

    try {
      setUpdating(true);
      const toggledTask = await taskService.toggleTaskCompletion(user.id, id, token);
      setTasks(tasks.map(task => task.id === id ? toggledTask : task));

      addNotification({
        type: 'success',
        title: toggledTask.completed ? 'Task Completed' : 'Task Marked Incomplete',
        message: `Task "${toggledTask.title}" has been ${toggledTask.completed ? 'marked as completed' : 'marked as incomplete'}`
      });

      return toggledTask;
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Failed to toggle task completion';
      setError(errorMsg);
      addNotification({
        type: 'error',
        title: 'Toggle Completion Failed',
        message: errorMsg
      });
      return null;
    } finally {
      setUpdating(false);
    }
  };

  // Load tasks when token and user become available
  useEffect(() => {
    if (token && user?.id) {
      fetchTasks();
    }
  }, [token, user?.id]);

  return {
    tasks,
    loading,
    error,
    creating,
    updating,
    deleting,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion
  };
};