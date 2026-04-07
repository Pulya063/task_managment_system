# Task Management System QA Portfolio Project

Task Management System is a portfolio-ready full-stack project designed to demonstrate Junior+/Middle QA Engineer skills across product analysis, manual testing, API testing, SQL validation, basic automation, and Agile collaboration.

## Project Highlights

- FastAPI backend with JWT authentication
- PostgreSQL-ready database design with SQLAlchemy
- React frontend for registration, login, profile management, dashboard metrics, and task CRUD
- Full QA artifact pack with 90 manual test cases
- Postman collection for positive and negative API coverage
- SQL validation queries for backend-to-database checks
- Agile documents, Jira-style bugs, and regression/cross-browser checklists
- Basic Playwright smoke automation example

## Tech Stack

- Backend: FastAPI, SQLAlchemy, JWT, Passlib
- Frontend: React, Vite, React Router
- Database: PostgreSQL via Docker Compose
- QA Tools: Postman, SQL, Playwright, Chrome/Firefox/Edge

## Repository Structure

- `backend/` FastAPI API, models, schemas, auth, seed data
- `frontend/` React application
- `frontend/src/test/` frontend unit/component tests with Vitest
- `qa/test-cases/` manual test scenarios
- `qa/checklists/` regression and cross-browser checklists
- `qa/qa-report.md` consolidated QA strategy and reporting summary
- `qa/test-execution-summary.md` execution and sign-off template
- `qa/bug-reports/` Jira-style defects
- `qa/postman/` API collection
- `qa/sql/` SQL validation queries
- `qa/agile/` sprint and strategy artifacts
- `qa/automation/` starter automation example

## Functional Coverage

### Users

- `POST /users/register`
- `POST /users/login`
- `GET /users/{id}`
- `PUT /users/{id}`
- `DELETE /users/{id}`

### Tasks

- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{id}`
- `PUT /tasks/{id}`
- `DELETE /tasks/{id}`
- `GET /tasks/dashboard/stats`

## Local Setup

### 1. Start PostgreSQL

```bash
docker compose up -d
```

### 2. Run backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Default backend URL: `http://127.0.0.1:8000`

Notes:

- The default `.env.example` is configured for PostgreSQL.
- The app also supports SQLite fallback through `database_url` default for quick local syntax checks.
- Demo users are seeded automatically when `SEED_DEMO_DATA=true`.

Seeded accounts:

- `alice.qa@example.com` / `Password123`
- `mark.dev@example.com` / `Password123`
- `nina.pm@example.com` / `Password123`

### 3. Run frontend

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

Default frontend URL: `http://127.0.0.1:5173`

## Automated Tests

### Backend unit, API, and integration tests

```bash
cd backend
python -m pytest
```

Included backend test layers:

- Unit tests for auth helpers and task helper functions
- API tests for users and tasks endpoints
- Integration tests for API-to-database consistency

### Frontend unit/component tests

```bash
cd frontend
npm test
```

Included frontend test layers:

- Component rendering and action tests for task table
- Route protection behavior tests for authenticated and unauthenticated flows

### UI end-to-end smoke automation

Playwright smoke example is available in:

- [playwright-smoke.spec.js](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/automation/playwright-smoke.spec.js)

Suggested run flow after installing Playwright in the frontend or QA automation environment:

- Start backend
- Start frontend
- Execute smoke scenario for login, create, assign, complete, and delete task

## QA Workflow

### Requirement Analysis

- Review authentication, task CRUD, assignment, and dashboard acceptance criteria
- Identify protected endpoints, role limitations, and validation rules
- Define high-risk areas: JWT handling, ownership rules, dashboard counts, and data consistency

### Manual Testing

- Full test case pack: [manual-test-cases.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/test-cases/manual-test-cases.md)
- Regression checklist: [regression-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/regression-checklist.md)
- Cross-browser checklist: [cross-browser-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/cross-browser-checklist.md)
- Responsive checklist: [responsive-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/responsive-checklist.md)
- QA report: [qa-report.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/qa-report.md)
- Test execution summary: [test-execution-summary.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/test-execution-summary.md)

### API Testing

- Import [task-management-system.postman_collection.json](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/postman/task-management-system.postman_collection.json)
- Run auth, CRUD, invalid data, and unauthorized scenarios

### SQL Validation

- Execute [validation-queries.sql](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/sql/validation-queries.sql) against PostgreSQL
- Compare SQL results with UI and API behavior

### Bug Reporting

- Example defects are documented in [jira-style-bug-reports.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/bug-reports/jira-style-bug-reports.md)
- Reusable reporting format is in [bug-report-template.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/bug-reports/bug-report-template.md)

### Agile Collaboration

- Sprint artifacts: [sprint-board.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/agile/sprint-board.md)
- Test strategy: [test-strategy.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/agile/test-strategy.md)

## Suggested Demo Flow

1. Login with the seeded QA account.
2. Create a high-priority task and assign it to another user.
3. Update the task to completed.
4. Verify dashboard metrics changed.
5. Run Postman requests for the same task flow.
6. Validate database rows with SQL queries.
7. Show documented test cases, bugs, and checklists.

## Basic Automation

Suggested automated flows:

- Login
- Create task
- Assign task
- Mark task completed
- Delete task

## Known Improvement Opportunities

- Add a dedicated `/users/me` endpoint to simplify frontend session bootstrap
- Add delete confirmation modal
- Extend automation with API setup/teardown and browser matrix runs
- Add CI pipeline for API smoke and frontend build validation
