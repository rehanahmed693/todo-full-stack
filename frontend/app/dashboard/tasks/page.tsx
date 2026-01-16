// frontend/app/dashboard/tasks/page.tsx
// Dashboard page

'use client';

import { useState, useEffect } from 'react';
import { Task } from '../../../lib/types';
import TaskList from '../../../components/tasks/TaskList';
import TaskFilters from '../../../components/tasks/TaskFilters';
import TaskForm from '../../../components/tasks/TaskForm';
import { useTasks } from '../../../hooks/useTasks';
import { useAuth } from '../../../hooks/useAuth';

export default function DashboardPage() {
  const { user } = useAuth();
  const { tasks, loading, error, fetchTasks, createTask, updateTask, deleteTask, toggleTaskCompletion, creating } = useTasks();
  const [filteredTasks, setFilteredTasks] = useState<Task[]>([]);
  const [showAddForm, setShowAddForm] = useState<boolean>(false);

  // Filters
  const [filters, setFilters] = useState({
    completed: null as boolean | null,
    search: ''
  });

  // Apply filters when tasks or filters change
  useEffect(() => {
    // Ensure tasks is always an array before attempting to iterate
    const tasksArray = Array.isArray(tasks) ? tasks : [];
    let result = [...tasksArray];

    // Apply completion filter
    if (filters.completed !== null) {
      result = result.filter(task => task.completed === filters.completed);
    }

    // Apply search filter
    if (filters.search) {
      const searchTerm = filters.search.toLowerCase();
      result = result.filter(task =>
        task.title.toLowerCase().includes(searchTerm) ||
        (task.description && task.description.toLowerCase().includes(searchTerm))
      );
    }

    setFilteredTasks(result);
  }, [tasks, filters]);

  const handleFilterChange = (newFilters: { completed: boolean | null; search: string }) => {
    setFilters(newFilters);
  };

  const handleAddTask = async (taskData: Omit<Task, 'id' | 'user_id' | 'created_at' | 'updated_at'>) => {
    const newTask = await createTask(taskData);
    if (newTask) {
      setShowAddForm(false);
    }
  };

  const handleCancelAdd = () => {
    setShowAddForm(false);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-white rounded-xl shadow-sm p-6 animate-pulse">
            <div className="h-8 bg-gray-200 rounded w-1/4 mb-6"></div>
            <div className="h-12 bg-gray-200 rounded w-32"></div>
          </div>

          <div className="mt-6 space-y-4">
            {[...Array(3)].map((_, i) => (
              <div key={i} className="bg-white rounded-xl shadow-sm p-6 animate-pulse">
                <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                <div className="h-4 bg-gray-200 rounded w-1/2"></div>
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-red-50 border-l-4 border-red-400 p-6 rounded-lg">
            <div className="flex items-start">
              <div className="flex-shrink-0">
                <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
              </div>
              <div className="ml-3">
                <p className="text-sm text-red-700 font-medium">Error loading tasks</p>
                <p className="mt-1 text-sm text-red-600">{error}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-xl shadow-sm p-6 mb-6">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">My Tasks</h1>
              <p className="text-sm text-gray-500 mt-1">{filteredTasks.length} {filteredTasks.length === 1 ? 'task' : 'tasks'}</p>
            </div>
            <button
              onClick={() => setShowAddForm(true)}
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
            >
              <svg className="-ml-1 mr-2 h-5 w-5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 5a1 1 0 011 1v3h3a1 1 0 110 2h-3v3a1 1 0 11-2 0v-3H6a1 1 0 110-2h3V6a1 1 0 011-1z" clipRule="evenodd" />
              </svg>
              Add Task
            </button>
          </div>
        </div>

        {showAddForm && (
          <div className="mb-6 bg-white rounded-xl shadow-sm p-6 border border-gray-200">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-lg font-semibold text-gray-900">Create New Task</h2>
              <button
                onClick={handleCancelAdd}
                className="text-gray-400 hover:text-gray-500"
              >
                <svg className="h-5 w-5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clipRule="evenodd" />
                </svg>
              </button>
            </div>
            <TaskForm
              onSubmit={handleAddTask}
              onCancel={handleCancelAdd}
              submitting={creating}
            />
          </div>
        )}

        <div className="bg-white rounded-xl shadow-sm p-6 mb-6">
          <TaskFilters onFilterChange={handleFilterChange} />
        </div>

        <div className="bg-white rounded-xl shadow-sm overflow-hidden">
          <TaskList
            tasks={filteredTasks}
            onUpdateTask={async (id, taskData) => {
              const result = await updateTask(id, taskData);
              return result;
            }}
            onDeleteTask={async (id) => {
              const result = await deleteTask(id);
              return result;
            }}
            onToggleCompletion={async (id) => {
              const result = await toggleTaskCompletion(id);
              return result;
            }}
          />
        </div>
      </div>
    </div>
  );
}