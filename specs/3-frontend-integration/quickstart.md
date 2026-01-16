# Quickstart Guide: Frontend & Integration – Full-Stack User Experience

## Overview
This guide provides a step-by-step approach to implementing the frontend integration for the task management application with Next.js, Better Auth, and JWT-based authentication.

## Prerequisites
- Node.js 18+ installed
- Access to the backend API (FastAPI with JWT authentication)
- BETTER_AUTH_SECRET configured to match backend
- Basic understanding of Next.js 16+ App Router

## Setup Steps

### 1. Initialize Next.js Project
```bash
npx create-next-app@latest frontend
cd frontend
```

### 2. Install Dependencies
```bash
npm install @better-auth/react @better-auth/client better-auth
npm install tailwindcss postcss autoprefixer
npm install @types/node @types/react @types/react-dom
```

### 3. Configure Tailwind CSS
```bash
npx tailwindcss init -p
```

### 4. Set Up Project Structure
Create the following directory structure:
```
frontend/
├── app/
│   ├── (auth)/
│   │   ├── login/
│   │   ├── register/
│   │   └── layout.tsx
│   ├── dashboard/
│   │   ├── page.tsx
│   │   └── tasks/
│   │       ├── page.tsx
│   │       ├── [id]/
│   │       └── new/
│   ├── layout.tsx
│   ├── page.tsx
│   └── providers.tsx
├── components/
│   ├── ui/
│   ├── auth/
│   ├── tasks/
│   └── layout/
├── lib/
│   ├── api.ts
│   ├── auth.ts
│   └── types.ts
├── hooks/
│   ├── useAuth.ts
│   └── useTasks.ts
└── styles/
    └── globals.css
```

## Implementation Steps

### 1. Configure Better Auth
Set up authentication provider in `app/providers.tsx`:
```tsx
'use client';
import { AuthProvider } from "@better-auth/react";

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <AuthProvider>
      {children}
    </AuthProvider>
  );
}
```

### 2. Create Centralized API Client
Implement `/lib/api.ts` with automatic JWT token attachment:
```ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const apiClient = {
  async get<T>(url: string) {
    const token = await getAccessToken();
    const response = await fetch(`${API_BASE_URL}${url}`, {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
    });
    return response.json() as Promise<T>;
  },

  async post<T, R>(url: string, data: R) {
    const token = await getAccessToken();
    const response = await fetch(`${API_BASE_URL}${url}`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
    });
    return response.json() as Promise<T>;
  },

  // Similar implementations for put, delete, patch...
};
```

### 3. Implement Authentication Components
Create login and registration forms in `/components/auth/`:
- `LoginForm.tsx` - Email/password login form
- `RegisterForm.tsx` - User registration form
- `ProtectedRoute.tsx` - Higher-order component for protected routes

### 4. Build Task Management Components
Create reusable components in `/components/tasks/`:
- `TaskList.tsx` - Displays all tasks for a user
- `TaskItem.tsx` - Individual task display with actions
- `TaskForm.tsx` - Create/edit task form
- `TaskFilters.tsx` - Filtering and search functionality

### 5. Implement Pages with App Router
Create pages in `/app/`:
- `app/page.tsx` - Landing page
- `app/(auth)/login/page.tsx` - Login page
- `app/(auth)/register/page.tsx` - Registration page
- `app/dashboard/tasks/page.tsx` - Main task dashboard

### 6. Add Responsive Design
Apply Tailwind CSS classes for responsive layouts:
- Mobile-first approach
- Grid and flexbox layouts
- Responsive breakpoints for all device sizes
- Accessible form elements and controls

## Environment Variables
Add to `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-shared-secret
```

## Testing the Implementation
1. Start the backend server
2. Run `npm run dev` in the frontend directory
3. Navigate to `http://localhost:3000`
4. Register a new account
5. Log in and verify task management functionality
6. Test responsive design on different screen sizes

## Common Integration Points
- Authentication state management with Better Auth
- JWT token automatic attachment to API requests
- User data isolation based on JWT user_id
- Loading and error state management in UI
- Form validation and user feedback

## Troubleshooting
- Ensure BETTER_AUTH_SECRET matches between frontend and backend
- Verify API endpoint URLs are correct
- Check CORS configuration if running on different ports
- Confirm JWT token is properly attached to requests