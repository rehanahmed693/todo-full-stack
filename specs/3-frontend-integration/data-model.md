# Data Model: Frontend & Integration – Full-Stack User Experience

## Frontend-Specific Data Structures

### Task Entity (Client-Side Representation)
```typescript
interface Task {
  id: string; // UUID from backend
  title: string;
  description: string | null;
  completed: boolean;
  user_id: string; // UUID of owner
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

interface CreateTaskRequest {
  title: string;
  description?: string | null;
}

interface UpdateTaskRequest {
  title?: string;
  description?: string | null;
  completed?: boolean;
}
```

### User Entity (Client-Side Representation)
```typescript
interface User {
  id: string; // UUID from backend
  email: string;
  email_verified: boolean;
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

interface LoginCredentials {
  email: string;
  password: string;
}

interface RegisterCredentials extends LoginCredentials {
  password: string;
}
```

### Session/Authentication Entity
```typescript
interface Session {
  user: User;
  expiresAt: Date;
  accessToken: string;
}

interface AuthResponse {
  access_token: string;
  token_type: string;
}
```

### UI State Entities
```typescript
interface TaskFilterOptions {
  completed?: boolean | null;
  search?: string | null;
  limit?: number;
  offset?: number;
}

interface ApiStatus {
  loading: boolean;
  error: string | null;
  success: boolean;
}

interface FormState<T> {
  data: T;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isValid: boolean;
}
```

## Data Flow Patterns

### Authentication Flow Data
1. User enters credentials → LoginCredentials
2. Authentication request → AuthResponse
3. Session establishment → Session object
4. Token attachment → Authorization header in API requests

### Task Management Data
1. Fetch tasks → Array<Task> from API
2. Create task → CreateTaskRequest → Task
3. Update task → UpdateTaskRequest → Task
4. Delete task → Boolean success response

### Filtering and Search
- Client-side filtering for performance
- Server-side filtering for large datasets
- Debounced search to reduce API calls

## Validation Rules

### Task Validation
- Title: Required, minimum 1 character, maximum 255 characters
- Description: Optional, maximum 1000 characters
- Completed: Boolean value only
- User ID: Must match authenticated user

### User Validation
- Email: Valid email format, maximum 255 characters
- Password: Minimum 8 characters for registration
- User ID: Must be valid UUID format

### Session Validation
- Token validity: Must be valid JWT format
- Expiration: Must be in the future
- User ID: Must match token's subject claim

## State Management Strategy

### Global State (Context)
- Current user session information
- Authentication status
- Global loading/error states

### Component State
- Form data and validation
- Local UI interactions
- Temporary data before API submission

### Server State (SWR/React Query)
- Cached API responses
- Background data synchronization
- Optimistic updates

## Error Handling Data Structure

```typescript
interface ApiError {
  message: string;
  code: string;
  details?: any;
}

interface ValidationError {
  field: string;
  message: string;
}

interface NetworkError {
  status: number;
  message: string;
  response: Response;
}
```

## Data Transformation Layer

### Backend to Frontend Mapping
- Backend UUIDs → Frontend strings
- Backend timestamps → ISO date strings
- Backend boolean responses → Typed success indicators

### Frontend to Backend Mapping
- Form data → API request objects
- User selections → Filter/query parameters
- UI states → Request headers and payloads