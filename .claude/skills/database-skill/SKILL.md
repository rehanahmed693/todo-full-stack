---
name: database-skill
description: Design and manage database schemas, create tables, and handle migrations efficiently.
---

# Database Skill

## Instructions

1. **Schema Design**
   - Define tables clearly with proper naming conventions
   - Specify primary keys and relationships (one-to-one, one-to-many, many-to-many)
   - Normalize data to reduce redundancy

2. **Creating Tables**
   - Use SQL or ORM (e.g., Sequelize, SQLAlchemy, Prisma)
   - Specify column types, defaults, constraints, and indexes
   - Include timestamps if needed (created_at, updated_at)

3. **Migrations**
   - Use migration tools for version control of schema changes
   - Ensure migrations are reversible
   - Test migrations in a development environment before production

4. **Best Practices**
   - Keep table names singular and meaningful
   - Use consistent naming conventions for columns
   - Avoid storing derived or redundant data
   - Index columns used frequently in queries
   - Document schema changes clearly

## Example Structure

```sql
-- Users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(50) UNIQUE NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Posts table
CREATE TABLE posts (
  id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(id),
  title VARCHAR(255) NOT NULL,
  content TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
