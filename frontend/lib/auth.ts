// frontend/lib/auth.ts
// Authentication service functions

import { apiClient } from './api';
import { LoginCredentials, RegisterCredentials, AuthResponse, User } from './types';

// Helper function to check if we're in the browser environment
const isBrowser = (): boolean => {
  return typeof window !== 'undefined';
};

// Login function
export const login = async (credentials: LoginCredentials): Promise<AuthResponse> => {
  try {
    const response = await apiClient.post<AuthResponse, LoginCredentials>('/auth/login', credentials);

    // Store token in localStorage only if we're in the browser
    if (isBrowser()) {
      localStorage.setItem('authToken', response.access_token);

      // Fetch and store user data using the new token
      try {
        const user = await fetchCurrentUser(response.access_token);
        // User data is already stored in localStorage by fetchCurrentUser
      } catch (userFetchError) {
        console.error('Error fetching user data after login:', userFetchError);
        // Continue with login even if user fetch fails
      }
    }

    return response;
  } catch (error) {
    console.error('Login error:', error);
    throw error;
  }
};

// Register function
export const register = async (credentials: RegisterCredentials): Promise<AuthResponse> => {
  try {
    // Register returns a User object, but we need to get a token
    // First register the user
    const registerResponse = await apiClient.post<User, RegisterCredentials>('/auth/register', credentials);

    // Then login to get the token (common pattern in authentication systems)
    const loginCredentials = {
      email: credentials.email,
      password: credentials.password
    };

    const loginResponse = await apiClient.post<AuthResponse, LoginCredentials>('/auth/login', loginCredentials);

    // Store token in localStorage only if we're in the browser
    if (isBrowser()) {
      localStorage.setItem('authToken', loginResponse.access_token);

      // Fetch and store user data using the new token
      try {
        const user = await fetchCurrentUser(loginResponse.access_token);
        // User data is already stored in localStorage by fetchCurrentUser
      } catch (userFetchError) {
        console.error('Error fetching user data after registration:', userFetchError);
        // Continue with registration even if user fetch fails
      }
    }

    return loginResponse;
  } catch (error) {
    console.error('Register error:', error);
    throw error;
  }
};

// Logout function
export const logout = (): void => {
  // Clear authentication data from storage only if we're in the browser
  if (isBrowser()) {
    localStorage.removeItem('authToken');
    localStorage.removeItem('user');
  }
};

// Get current user
export const getCurrentUser = (): User | null => {
  if (!isBrowser()) {
    return null;
  }

  const userData = localStorage.getItem('user');
  if (userData) {
    try {
      return JSON.parse(userData);
    } catch (error) {
      console.error('Error parsing user data:', error);
      return null;
    }
  }
  return null;
};

// Fetch current user from API
export const fetchCurrentUser = async (token: string): Promise<User> => {
  try {
    const response = await apiClient.get<User>('/auth/me', token);
    // Store user data in localStorage
    if (isBrowser()) {
      localStorage.setItem('user', JSON.stringify(response));
    }
    return response;
  } catch (error) {
    console.error('Error fetching current user:', error);
    throw error;
  }
};

// Get auth token
export const getAuthToken = (): string | null => {
  if (!isBrowser()) {
    return null;
  }

  return localStorage.getItem('authToken');
};

// Check if user is authenticated
export const isAuthenticated = (): boolean => {
  const token = getAuthToken();
  // In a real implementation, we would also verify token validity
  return !!token;
};

// Verify token
export const verifyToken = async (token: string): Promise<boolean> => {
  try {
    // In a real implementation, this would call a backend endpoint to verify the token
    // For now, we'll just check if the token exists and has the expected format
    return token.startsWith('ey'); // JWT tokens start with 'ey'
  } catch (error) {
    console.error('Error verifying token:', error);
    return false;
  }
};