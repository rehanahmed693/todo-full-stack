// frontend/app/dashboard/tasks/[id]/page.tsx
// Edit task page

'use client';

import { useRouter, useParams } from 'next/navigation';
import { useEffect, useState } from 'react';
import { Task } from '../../../../lib/types';
import { useTasks } from '../../../../hooks/useTasks';
import TaskForm from '../../../../components/tasks/TaskForm';
import { useNotification } from '../../../../contexts/NotificationContext';

export default function EditTaskPage() {
  const router = useRouter();
  const params = useParams();
  const taskId = params.id as string;
  const { tasks, loading, updateTask, updating } = useTasks();
  const { addNotification } = useNotification();
  const [task, setTask] = useState<Task | null>(null);

  useEffect(() => {
    if (tasks.length > 0) {
      const foundTask = tasks.find(t => t.id === taskId);
      if (foundTask) {
        setTask(foundTask);
      } else {
        // If task not found in current list, we might need to fetch it specifically
        // For now, redirect to tasks list
        router.push('/dashboard/tasks');
      }
    }
  }, [tasks, taskId, router]);

  const handleUpdateTask = async (taskData: { title: string; description?: string; completed?: boolean }) => {
    if (!task) return;

    const result = await updateTask(task.id, taskData);

    if (result) {
      addNotification({
        type: 'success',
        title: 'Task Updated Successfully',
        message: `Task "${result.title}" has been updated successfully`
      });

      // Redirect to the tasks dashboard after successful update
      router.push('/dashboard/tasks');
      router.refresh(); // Refresh to show the updated task
    } else {
      addNotification({
        type: 'error',
        title: 'Task Update Failed',
        message: 'There was an error updating the task. Please try again.'
      });
    }
  };

  const handleCancel = () => {
    router.push('/dashboard/tasks');
  };

  // Show loading state if we're still looking for the task
  if (loading && !task) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  // If task not found, show an error message
  if (!task) {
    return (
      <div className="bg-red-50 border-l-4 border-red-400 p-4 mb-6">
        <div className="flex">
          <div className="text-red-700">
            <p className="text-sm">Task not found. It may have been deleted or the URL is incorrect.</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <h1 className="text-2xl font-bold text-gray-900 mb-6">Edit Task</h1>

        <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
          <TaskForm
            task={task}
            onSubmit={handleUpdateTask}
            onCancel={handleCancel}
            submitting={updating}
          />
        </div>
      </div>
    </div>
  );
}