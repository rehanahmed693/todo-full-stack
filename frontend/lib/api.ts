// frontend/lib/api.ts
// Centralized API client with JWT token attachment

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

interface ApiResponse<T> {
  data: T;
  error?: string;
}

class ApiClient {
  private baseUrl: string;

  constructor() {
    this.baseUrl = API_BASE_URL;
  }

  private async request<T>(url: string, options: RequestInit = {}): Promise<T> {
    let response: Response;

    try {
      response = await fetch(`${this.baseUrl}${url}`, {
        ...options,
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
        },
      });
    } catch (networkError) {
      // Handle network errors (e.g., server unreachable, DNS issues)
      console.error(`Network error when requesting ${url}:`, networkError);
      console.error(`Attempted to connect to: ${this.baseUrl}${url}`);

      // Provide more specific error message based on common issues
      let errorMessage = 'Network error: Unable to reach the server. Please check your connection.';

      // Check if the server is accessible by trying a simple health check
      try {
        const healthCheck = await fetch(`${this.baseUrl}/health`);
        if (!healthCheck.ok) {
          errorMessage = `Server is not responding. Status: ${healthCheck.status}. Please ensure the backend server is running.`;
        }
      } catch (healthError) {
        errorMessage = 'Server is not accessible. Please ensure the backend server is running on the configured URL.';
      }

      throw new Error(errorMessage);
    }

    if (!response.ok) {
      let errorData;
      try {
        errorData = await response.json();
      } catch (parseError) {
        // If we can't parse the error response, use generic error info
        errorData = {
          detail: `HTTP error! status: ${response.status}`,
          status: response.status
        };
      }

      console.error(`API request failed:`, errorData);
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }

    // For 204 No Content responses, don't try to parse JSON
    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  async get<T>(url: string, token?: string): Promise<T> {
    const headers: Record<string, string> = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return this.request<T>(url, {
      method: 'GET',
      headers,
    });
  }

  async post<T, R>(url: string, data: R, token?: string): Promise<T> {
    const headers: Record<string, string> = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return this.request<T>(url, {
      method: 'POST',
      headers,
      body: JSON.stringify(data),
    });
  }

  async put<T, R>(url: string, data: R, token?: string): Promise<T> {
    const headers: Record<string, string> = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return this.request<T>(url, {
      method: 'PUT',
      headers,
      body: JSON.stringify(data),
    });
  }

  async delete<T>(url: string, token?: string): Promise<T> {
    const headers: Record<string, string> = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return this.request<T>(url, {
      method: 'DELETE',
      headers,
    });
  }

  async patch<T, R>(url: string, data: R, token?: string): Promise<T> {
    const headers: Record<string, string> = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return this.request<T>(url, {
      method: 'PATCH',
      headers,
      body: JSON.stringify(data),
    });
  }
}

export const apiClient = new ApiClient();

// Export types for better TypeScript integration
export type { ApiResponse };