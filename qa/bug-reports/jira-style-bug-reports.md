# Jira-Style Bug Reports

## BUG-101: Non-owner can see delete button for tasks they cannot delete

- Type: Bug
- Priority: Medium
- Severity: Medium
- Environment: React frontend, FastAPI backend
- Preconditions: Login as a user assigned to a task owned by another user
- Steps to Reproduce:
  1. Open Dashboard.
  2. Find a task assigned to the logged-in user but owned by another user.
  3. Observe the Actions column.
- Actual Result: Delete button is visible even though backend forbids deletion.
- Expected Result: Delete action should be hidden or disabled for non-owners.
- Notes: Current behavior still protects data at API level, but creates avoidable UX confusion.

## BUG-102: Session state depends on successful `/users` call after login

- Type: Bug
- Priority: High
- Severity: Medium
- Environment: React frontend
- Preconditions: Backend login endpoint is available, user list endpoint temporarily fails or is blocked
- Steps to Reproduce:
  1. Submit valid credentials.
  2. Simulate `/users` request failure after token issuance.
  3. Observe application state.
- Actual Result: Token may be stored but frontend user bootstrap fails.
- Expected Result: App should derive current user from a dedicated profile/me endpoint or decoded token subject.
- Notes: Good improvement candidate for a production hardening backlog item.

## BUG-103: No delete confirmation modal for destructive action

- Type: Bug
- Priority: Low
- Severity: Low
- Environment: React frontend
- Preconditions: User owns at least one task
- Steps to Reproduce:
  1. Click Delete on an owned task.
  2. Observe immediate deletion.
- Actual Result: Task deletes instantly with no confirmation.
- Expected Result: User should confirm destructive action.
- Notes: Suitable usability improvement.
