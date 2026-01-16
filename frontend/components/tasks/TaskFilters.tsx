// frontend/components/tasks/TaskFilters.tsx
// TaskFilters component

import { useState } from 'react';

interface TaskFiltersProps {
  onFilterChange: (filters: { completed: boolean | null; search: string }) => void;
}

export default function TaskFilters({ onFilterChange }: TaskFiltersProps) {
  const [completed, setCompleted] = useState<string>('all');
  const [search, setSearch] = useState<string>('');

  const handleCompletedChange = (value: string) => {
    setCompleted(value);
    let completedFilter: boolean | null = null;
    if (value === 'completed') {
      completedFilter = true;
    } else if (value === 'pending') {
      completedFilter = false;
    }

    onFilterChange({
      completed: completedFilter,
      search
    });
  };

  const handleSearchChange = (value: string) => {
    setSearch(value);
    let completedFilter: boolean | null = null;
    if (completed === 'completed') {
      completedFilter = true;
    } else if (completed === 'pending') {
      completedFilter = false;
    }

    onFilterChange({
      completed: completedFilter,
      search: value
    });
  };

  return (
    <div className="flex flex-col sm:flex-row gap-4">
      <div className="flex-1">
        <label htmlFor="statusFilter" className="block text-sm font-medium text-gray-700 mb-2">
          Status
        </label>
        <select
          id="statusFilter"
          value={completed}
          onChange={(e) => handleCompletedChange(e.target.value)}
          className="w-full px-3 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 sm:text-sm transition-colors duration-200"
        >
          <option value="all">All Tasks</option>
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>
      </div>

      <div className="flex-1">
        <label htmlFor="searchFilter" className="block text-sm font-medium text-gray-700 mb-2">
          Search
        </label>
        <div className="relative">
          <input
            type="text"
            id="searchFilter"
            placeholder="Search tasks..."
            value={search}
            onChange={(e) => handleSearchChange(e.target.value)}
            className="w-full px-3 py-2 pl-10 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 sm:text-sm transition-colors duration-200"
          />
          <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
            <svg className="h-5 w-5 text-gray-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
              <path fillRule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clipRule="evenodd" />
            </svg>
          </div>
        </div>
      </div>
    </div>
  );
}