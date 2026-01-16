// frontend/hooks/useAuth.ts
// Custom hook for authentication

import { useState, useEffect } from 'react';
import { login as authServiceLogin, register as authServiceRegister, logout as authServiceLogout, getCurrentUser, getAuthToken, isAuthenticated as authServiceIsAuthenticated, fetchCurrentUser } from '../lib/auth';
import { LoginCredentials, RegisterCredentials, User } from '../lib/types';

interface UseAuthReturn {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  register: (credentials: RegisterCredentials) => Promise<void>;
  logout: () => void;
  error: string | null;
}

// Helper function to check if we're in the browser environment
const isBrowser = (): boolean => {
  return typeof window !== 'undefined';
};

export const useAuth = (): UseAuthReturn => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [isAuthenticatedState, setIsAuthenticated] = useState<boolean>(false);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  // Check for existing session on mount
  useEffect(() => {
    if (!isBrowser()) {
      // If we're not in the browser, we can't access localStorage
      setIsLoading(false);
      return;
    }

    const storedToken = getAuthToken();
    const storedUser = getCurrentUser();

    if (storedToken) {
      setToken(storedToken);
      if (storedUser) {
        setUser(storedUser);
      } else {
        // If we have a token but no user data, fetch the user data
        // This handles cases where user data wasn't properly stored
        const fetchUserData = async () => {
          try {
            const user = await fetchCurrentUser(storedToken);
            setUser(user);
          } catch (error) {
            console.error('Error fetching user data on mount:', error);
          }
        };

        fetchUserData();
      }
    }

    setIsAuthenticated(authServiceIsAuthenticated());
    setIsLoading(false);
  }, []);

  const login = async (credentials: LoginCredentials) => {
    setError(null);
    setIsLoading(true);

    try {
      const response = await authServiceLogin(credentials);

      // The auth service now fetches and stores user data, so we can get it
      const currentUser = getCurrentUser();

      setToken(response.access_token);
      if (currentUser) {
        setUser(currentUser);
      }

      if (isBrowser()) {
        setIsAuthenticated(authServiceIsAuthenticated());
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed');
      throw err;
    } finally {
      setIsLoading(false);
    }
  };

  const register = async (credentials: RegisterCredentials) => {
    setError(null);
    setIsLoading(true);

    try {
      const response = await authServiceRegister(credentials);

      // The auth service now fetches and stores user data, so we can get it
      const currentUser = getCurrentUser();

      setToken(response.access_token);
      if (currentUser) {
        setUser(currentUser);
      }

      if (isBrowser()) {
        setIsAuthenticated(authServiceIsAuthenticated());
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Registration failed');
      throw err;
    } finally {
      setIsLoading(false);
    }
  };

  const logout = () => {
    authServiceLogout();
    setToken(null);
    setUser(null);
    if (isBrowser()) {
      setIsAuthenticated(authServiceIsAuthenticated());
    }
  };

  return {
    user,
    token,
    isAuthenticated: isAuthenticatedState,
    isLoading,
    login,
    register,
    logout,
    error
  };
};