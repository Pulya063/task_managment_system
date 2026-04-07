# QA Report

## Objective

Provide a portfolio-grade QA strategy and evidence pack for a Task Management System covering frontend, backend API, database consistency, and collaboration-ready defect reporting.

## Test Scope

- Functional testing of registration, login/logout, profile update, task CRUD, assignment, status updates, priorities, and dashboard metrics
- Regression testing of all core workflows after changes
- Cross-browser testing in Chrome, Firefox, Edge, and Safari
- Responsive testing on desktop, tablet, and mobile viewports
- API testing for users and tasks endpoints with positive and negative cases
- Database testing using SQL validation for key operations
- Negative testing for invalid credentials, invalid payloads, unauthorized access, invalid IDs, and expired JWTs

## Test Artifacts

- Manual tests: [manual-test-cases.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/test-cases/manual-test-cases.md)
- Regression checklist: [regression-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/regression-checklist.md)
- Cross-browser checklist: [cross-browser-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/cross-browser-checklist.md)
- Responsive checklist: [responsive-checklist.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/checklists/responsive-checklist.md)
- Postman collection: [task-management-system.postman_collection.json](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/postman/task-management-system.postman_collection.json)
- SQL scripts: [validation-queries.sql](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/sql/validation-queries.sql)
- Bug examples: [jira-style-bug-reports.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/bug-reports/jira-style-bug-reports.md)
- Bug template: [bug-report-template.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/bug-reports/bug-report-template.md)
- Execution summary: [test-execution-summary.md](/C:/Users/Pulya/PycharmProjects/QA_Enginee/qa/test-execution-summary.md)

## Recommended Execution Order

1. Run API auth smoke tests and verify JWT-protected access.
2. Execute critical functional scenarios in UI.
3. Validate database state for each key operation.
4. Run regression checklist on stable build.
5. Complete cross-browser and responsive checks.
6. Execute automation smoke flow for demo value.

## Risks and Observations

- Frontend session bootstrap currently depends on a follow-up user list call after login.
- Delete action is visible to non-owners even though backend correctly blocks deletion.
- Expired JWT behavior should be explicitly validated in Postman using a prepared expired token.

## Automation Scope

Optional automation should cover:

- Login
- Create task
- Assign task
- Update status
- Delete task
