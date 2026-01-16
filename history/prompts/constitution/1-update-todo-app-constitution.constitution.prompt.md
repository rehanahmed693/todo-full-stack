---
id: 1
title: update-todo-app-constitution
stage: constitution
date: 2026-01-13
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: hasse
command: /sp.constitution
labels: ["constitution", "todo-app", "hackathon", "spec-driven"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

/sp.constitution

Project: Todo Full-Stack Web Application – Hackathon Phase 2

Core principles:
- Functionality first: Implement all basic-level features as web application
- Security and user isolation: JWT-based authentication with Better Auth
- Clarity and maintainability: Clean REST API, modular backend, reusable frontend components
- Spec-driven development: All work guided by Spec-Kit Plus specifications
- Reproducibility: All API calls, database schema, and UI flows must be consistent and testable
- Performance: Efficient DB queries and responsive frontend

Key standards:
- Task CRUD operations fully implemented and tested
- User authentication via JWT, stateless backend
- Frontend responsive and interactive using Next.js 16+ and Tailwind CSS
- Database schema optimized for Neon Serverless PostgreSQL
- API endpoints follow REST conventions
- Spec references must be followed for all implementation steps
- Version control and commits for every spec-driven change

Constraints:
- Backend: FastAPI + SQLModel

## Response snapshot

Updated the constitution file with specific principles and standards for the Todo Full-Stack Web Application. Created a comprehensive constitution document with six core principles, key standards, and technical constraints. The file now contains concrete guidance instead of template placeholders.

## Outcome

- ✅ Impact: Updated constitution file with project-specific principles and standards
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated from template to concrete constitution
- 🔁 Next prompts: Ready for spec and plan creation based on this constitution
- 🧠 Reflection: Successfully transformed template into actionable project constitution

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - Constitution properly filled with concrete values
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature spec based on this constitution