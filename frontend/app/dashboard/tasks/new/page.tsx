// frontend/app/dashboard/tasks/new/page.tsx
// New task page

'use client';

import { useRouter } from 'next/navigation';
import { useTasks } from '../../../../hooks/useTasks';
import TaskForm from '../../../../components/tasks/TaskForm';
import { useNotification } from '../../../../contexts/NotificationContext';

export default function NewTaskPage() {
  const router = useRouter();
  const { createTask, creating } = useTasks();
  const { addNotification } = useNotification();

  const handleCreateTask = async (taskData: { title: string; description?: string; completed?: boolean }) => {
    const result = await createTask(taskData);

    if (result) {
      addNotification({
        type: 'success',
        title: 'Task Created Successfully',
        message: `Task "${result.title}" has been created successfully`
      });

      // Redirect to the tasks dashboard after successful creation
      router.push('/dashboard/tasks');
      router.refresh(); // Refresh to show the new task
    } else {
      addNotification({
        type: 'error',
        title: 'Task Creation Failed',
        message: 'There was an error creating the task. Please try again.'
      });
    }
  };

  const handleCancel = () => {
    router.push('/dashboard/tasks');
  };

  return (
    <div className="max-w-2xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <h1 className="text-2xl font-bold text-gray-900 mb-6">Create New Task</h1>

        <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
          <TaskForm
            onSubmit={handleCreateTask}
            onCancel={handleCancel}
            submitting={creating}
          />
        </div>
      </div>
    </div>
  );
}