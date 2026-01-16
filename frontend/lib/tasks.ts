// frontend/lib/tasks.ts
// Task service functions

import { Task } from './types';
import { apiClient } from './api';

export interface CreateTaskData {
  title: string;
  description?: string;
  completed?: boolean;
}

export interface UpdateTaskData {
  title?: string;
  description?: string;
  completed?: boolean;
}

class TaskService {
  /**
   * Fetch all tasks for the authenticated user
   */
  async getUserTasks(userId: string, token: string): Promise<Task[]> {
    try {
      // The API returns a plain array, not an object with a 'tasks' property
      const response = await apiClient.get<Task[]>(`/api/${userId}/tasks`, token);
      return Array.isArray(response) ? response : [];
    } catch (error) {
      console.error('Error fetching user tasks:', error);
      throw error;
    }
  }

  /**
   * Fetch a specific task by ID
   */
  async getTaskById(userId: string, id: string, token: string): Promise<Task> {
    try {
      const response = await apiClient.get<Task>(`/api/${userId}/tasks/${id}`, token);
      return response;
    } catch (error) {
      console.error(`Error fetching task with id ${id}:`, error);
      throw error;
    }
  }

  /**
   * Create a new task
   */
  async createTask(userId: string, taskData: CreateTaskData, token: string): Promise<Task> {
    try {
      const response = await apiClient.post<Task, CreateTaskData>(`/api/${userId}/tasks`, taskData, token);
      return response;
    } catch (error) {
      console.error('Error creating task:', error);
      throw error;
    }
  }

  /**
   * Update an existing task
   */
  async updateTask(userId: string, id: string, taskData: UpdateTaskData, token: string): Promise<Task> {
    try {
      const response = await apiClient.put<Task, UpdateTaskData>(`/api/${userId}/tasks/${id}`, taskData, token);
      return response;
    } catch (error) {
      console.error(`Error updating task with id ${id}:`, error);
      throw error;
    }
  }

  /**
   * Delete a task
   */
  async deleteTask(userId: string, id: string, token: string): Promise<void> {
    try {
      await apiClient.delete(`/api/${userId}/tasks/${id}`, token);
    } catch (error) {
      console.error(`Error deleting task with id ${id}:`, error);
      throw error;
    }
  }

  /**
   * Toggle task completion status
   */
  async toggleTaskCompletion(userId: string, id: string, token: string): Promise<Task> {
    try {
      const currentTask = await this.getTaskById(userId, id, token);
      const response = await apiClient.patch<Task, { completed: boolean }>(
        `/api/${userId}/tasks/${id}/complete`,
        { completed: !currentTask.completed },
        token
      );
      return response;
    } catch (error) {
      console.error(`Error toggling task completion for id ${id}:`, error);
      throw error;
    }
  }
}

export const taskService = new TaskService();