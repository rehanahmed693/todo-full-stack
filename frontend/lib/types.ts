// frontend/lib/types.ts
// TypeScript type definitions for entities

export interface Task {
  id: string; // UUID from backend
  title: string;
  description: string | null;
  completed: boolean;
  user_id: string; // UUID of owner
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

export interface CreateTaskRequest {
  title: string;
  description?: string | null;
}

export interface UpdateTaskRequest {
  title?: string;
  description?: string | null;
  completed?: boolean;
}

export interface User {
  id: string; // UUID from backend
  email: string;
  email_verified: boolean;
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterCredentials extends LoginCredentials {
  password: string;
}

export interface Session {
  user: User;
  expiresAt: Date;
  accessToken: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
}

export interface TaskFilterOptions {
  completed?: boolean | null;
  search?: string | null;
  limit?: number;
  offset?: number;
}

export interface ApiStatus {
  loading: boolean;
  error: string | null;
  success: boolean;
}

export interface FormState<T> {
  data: T;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isValid: boolean;
}

export interface ApiError {
  message: string;
  code: string;
  details?: any;
}

export interface ValidationError {
  field: string;
  message: string;
}

export interface NetworkError {
  status: number;
  message: string;
  response: Response;
}