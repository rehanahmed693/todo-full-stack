# Data Model: Authentication & Security – JWT-Based User Isolation

## Overview
This document defines the authentication-related data models and JWT token structure for the task management system.

## Entity: User

### Fields
- **id** (UUID, Primary Key, Required)
  - Unique identifier for each user
  - Auto-generated using UUID4
  - Immutable after creation

- **email** (String, Required)
  - User's email address for identification
  - Maximum length: 255 characters
  - Must be unique across all users
  - Used for login and account identification

- **password_hash** (String, Required)
  - Bcrypt hash of the user's password
  - Stored securely, never the plain text password
  - Required for authentication

- **email_verified** (Boolean, Required)
  - Indicates whether the user's email has been verified
  - Default value: False
  - Prevents login until verification is complete

- **created_at** (DateTime, Required)
  - Timestamp of when the user account was created
  - Automatically set on record creation
  - Immutable after creation

- **updated_at** (DateTime, Required)
  - Timestamp of when the user account was last modified
  - Automatically updated on record changes
  - Updates on every modification

### Constraints
- **Not Null**: id, email, password_hash, email_verified, created_at, updated_at
- **Unique**: email field
- **Check**: email format validation
- **Default**: email_verified = False, created_at = now(), updated_at = now()

### Indexes
- **Primary Key**: id
- **Unique**: email (for efficient lookup and uniqueness enforcement)

## JWT Token Structure

### Access Token Payload
- **sub** (Subject - String, Required)
  - The user's unique identifier (user_id)
  - Used to identify the user making the request

- **email** (String, Required)
  - The user's email address
  - Included for reference without database lookup

- **exp** (Expiration Time - Integer, Required)
  - Unix timestamp for when the token expires
  - Used to determine token validity

- **iat** (Issued At - Integer, Required)
  - Unix timestamp for when the token was issued
  - Used for token lifetime tracking

- **jti** (JWT ID - String, Optional)
  - Unique identifier for the token
  - Used for token blacklisting if needed

### Token Metadata
- **Algorithm**: RS256 or HS256 (depending on key type)
- **Secret**: Shared via BETTER_AUTH_SECRET environment variable
- **Expiration**: 7 days (as specified in requirements)
- **Refresh Token**: Available for extended sessions

## Session Management

### Session State
- **Frontend**: Managed by Better Auth with automatic token refresh
- **Backend**: Stateless - no server-side session storage
- **Token Lifecycle**: Valid until expiration or explicit logout

## Authentication Flow

### Login Process
1. User submits email and password
2. System verifies credentials against stored password_hash
3. System generates JWT access token with user information
4. Token is returned to frontend for storage and use

### Token Validation Process
1. Request includes Authorization header with Bearer token
2. Backend extracts and decodes JWT token
3. Token signature is verified using shared secret
4. Token expiration is checked
5. User identity is extracted from token payload
6. Request proceeds with authenticated user context

## Security Considerations

### Token Security
- **Transmission**: Always over HTTPS in production
- **Storage**: In httpOnly cookies to prevent XSS access
- **Rotation**: Regular secret rotation strategy
- **Blacklisting**: Mechanism available if needed for compromised tokens

### User Isolation
- **Validation**: JWT user_id must match route user_id parameter
- **Database**: All queries filtered by authenticated user_id
- **Access Control**: Prevents cross-user data access