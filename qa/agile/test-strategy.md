# Test Strategy

## Objective

Demonstrate practical QA ownership over a small but realistic web product with emphasis on authentication, CRUD workflows, API correctness, SQL validation, and collaboration artifacts.

## Test Levels

- Manual functional testing for frontend and end-to-end flows
- API testing in Postman for positive, negative, and authorization scenarios
- SQL validation for user and task persistence checks
- Basic automation for smoke coverage of core flows
- Cross-browser and responsive verification

## In Scope

- Registration, login, logout
- Profile updates
- Task creation, update, deletion, assignment
- Dashboard statistics
- Protected route and token-based access behavior

## Out of Scope

- Performance testing
- Accessibility audit with specialized tooling
- Email verification
- Password reset

## Risks

- Frontend currently derives logged-in user through `/users` list lookup rather than a dedicated `/me` endpoint
- SQLite is allowed for local fallback, while target portfolio setup is PostgreSQL
- No confirmation dialog for task deletion

## Mitigation

- Track known issues in bug report file
- Use Postman and SQL checks to verify backend independently from UI
- Keep seeded demo data for repeatable smoke tests
