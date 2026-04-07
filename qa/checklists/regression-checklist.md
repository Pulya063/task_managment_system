# Regression Checklist

## Authentication

- User can register with valid data
- Duplicate registration is blocked
- User can login with valid credentials
- Invalid login shows correct error
- Logout clears session
- Direct access to protected routes redirects to login

## Profile

- Profile page loads current user details
- Profile update saves name, email, job title, and bio
- Duplicate email update is blocked
- Password update works

## Tasks

- User can create a task
- User can edit task title, description, priority, and status
- User can assign task to another user
- User can remove assignee
- Owner can delete task
- Non-owner cannot delete task
- Task list refreshes correctly after CRUD actions

## Dashboard

- Total task count is correct
- Completed task count is correct
- In-progress task count is correct
- High-priority task count is correct

## Security

- Protected APIs reject missing token
- Invalid token is rejected
- User cannot edit another user profile
- User cannot view unrelated task details

## API Smoke

- `POST /users/register`
- `POST /users/login`
- `GET /users`
- `GET /tasks`
- `POST /tasks`
- `PUT /tasks/{id}`
- `DELETE /tasks/{id}`
