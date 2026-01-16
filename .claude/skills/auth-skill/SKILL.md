---
name: auth-skill
description: Build robust authentication flows with signup, signin, password hashing, JWT tokens, and better auth integration.
---

# Authentication Skill

## Instructions

1. **User Signup**
   - Accept `username`, `email`, and `password`.
   - Validate input (email format, password strength).
   - Hash password securely using bcrypt or argon2.
   - Store user in the database with hashed password.
   - Return success message or error on failure.

2. **User Signin**
   - Accept `email` and `password`.
   - Verify user exists.
   - Compare password with hashed password stored in database.
   - Generate JWT token on successful login.
   - Return token and user details.

3. **Password Management**
   - Hash passwords securely before saving.
   - Provide password reset functionality (optional).
   - Validate password strength (minimum length, characters).

4. **JWT Tokens**
   - Use JWT for session management.
   - Include `userId`, `email`, `role` in payload.
   - Set token expiry (e.g., 1 hour).
   - Verify token on protected routes.

5. **Better Auth Integration**
   - Optional OAuth login (Google, GitHub, etc.).
   - Role-based access control.
   - Protect sensitive routes using token verification middleware.

## Best Practices
- Never store plain text passwords.
- Use strong hashing algorithms like bcrypt/argon2.
- Set secure HTTP-only cookies for tokens if using web apps.
- Validate input to prevent injection attacks.
- Keep API responses consistent (status, message, data).

## Example Structure (Node.js + Express)
```javascript
import express from 'express';
import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';
import { User } from './models/user.js';

const router = express.Router();
const JWT_SECRET = process.env.JWT_SECRET;

// Signup
router.post('/signup', async (req, res) => {
  const { username, email, password } = req.body;
  const hashedPassword = await bcrypt.hash(password, 10);
  const user = await User.create({ username, email, password: hashedPassword });
  res.status(201).json({ message: 'User created successfully', userId: user.id });
});

// Signin
router.post('/signin', async (req, res) => {
  const { email, password } = req.body;
  const user = await User.findOne({ email });
  if (!user) return res.status(404).json({ message: 'User not found' });

  const validPassword = await bcrypt.compare(password, user.password);
  if (!validPassword) return res.status(401).json({ message: 'Invalid credentials' });

  const token = jwt.sign({ userId: user.id, email: user.email }, JWT_SECRET, { expiresIn: '1h' });
  res.json({ message: 'Login successful', token });
});

// Protected route example
router.get('/profile', verifyToken, async (req, res) => {
  const user = await User.findById(req.user.userId);
  res.json({ user });
});

function verifyToken(req, res, next) {
  const token = req.headers['authorization']?.split(' ')[1];
  if (!token) return res.status(403).json({ message: 'No token provided' });
  
  jwt.verify(token, JWT_SECRET, (err, decoded) => {
    if (err) return res.status(401).json({ message: 'Invalid token' });
    req.user = decoded;
    next();
  });
}

export default router;
