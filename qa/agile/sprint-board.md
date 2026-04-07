# Agile Workflow Snapshot

## Epic

Build and validate a Task Management System that demonstrates product thinking, API understanding, structured testing, and collaboration quality expected from a Junior+/Middle QA Engineer.

## User Stories

| ID | Story | Acceptance Criteria |
| --- | --- | --- |
| US-01 | As a user, I want to register and log in so that I can securely access my tasks. | Registration creates account, login returns JWT, protected pages require authentication. |
| US-02 | As a user, I want to create and manage tasks so that I can track work items. | User can create, update, and delete owned tasks. |
| US-03 | As a user, I want to assign tasks to teammates so that collaboration is visible. | User can assign tasks to existing users and update assignment later. |
| US-04 | As a user, I want to view dashboard metrics so that I can understand workload and status distribution. | Stats match the database and visible task list. |
| US-05 | As a QA Engineer, I want reproducible test assets so that I can run regression and report issues clearly. | Test cases, Postman collection, SQL checks, bug reports, and checklist are available. |

## Sprint Backlog

| Status | Item | Owner |
| --- | --- | --- |
| Done | Define API contract for users and tasks | QA/BA |
| Done | Implement JWT authentication | Backend |
| Done | Implement task CRUD and assignment | Backend |
| Done | Build dashboard and profile UI | Frontend |
| Done | Prepare manual test suite | QA |
| Done | Prepare Postman collection | QA |
| Done | Prepare SQL validation scripts | QA |
| Done | Document defects and risks | QA |

## Definition of Done

- Feature works in UI and API layers.
- Test cases are mapped to acceptance criteria.
- Critical defects are fixed or explicitly accepted.
- Regression checklist completed.
- README explains setup and QA workflow.
