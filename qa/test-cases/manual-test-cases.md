# Task Management System Manual Test Cases

## Scope

This suite demonstrates Junior+/Middle QA Engineer coverage across UI, API-backed workflows, validation, security, usability, and dashboard behavior. Priority and severity are written to support sprint planning and regression selection.

## Test Cases

| ID | Module | Test Case | Preconditions | Steps | Expected Result | Priority | Severity |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-001 | Registration | Register with valid data | User is on Register page | Enter valid name, email, password, job title, bio and submit | Account is created and user is redirected to dashboard | High | High |
| TC-002 | Registration | Register with existing email | Existing account exists | Enter duplicate email and submit | Error about duplicate email is shown | High | Medium |
| TC-003 | Registration | Register with empty full name | User is on Register page | Leave full name blank and submit | Validation prevents submission | Medium | Medium |
| TC-004 | Registration | Register with invalid email format | User is on Register page | Enter malformed email and submit | Validation error is shown | High | Medium |
| TC-005 | Registration | Register with password shorter than 8 chars | User is on Register page | Enter short password and submit | Validation prevents submission | High | Medium |
| TC-006 | Registration | Register with very long bio | User is on Register page | Enter bio longer than limit and submit | Validation rejects oversized input | Low | Low |
| TC-007 | Registration | Trim spaces from email | User is on Register page | Enter valid email with leading/trailing spaces | Registration succeeds only if normalized correctly or validation message appears consistently | Medium | Low |
| TC-008 | Registration | Refresh after successful registration | User just registered | Refresh browser on dashboard | Session remains active and dashboard still loads | Medium | Medium |
| TC-009 | Login | Login with valid seeded account | Seeded user exists | Enter valid email/password and submit | User receives access and protected pages open | High | High |
| TC-010 | Login | Login with wrong password | Seeded user exists | Enter valid email and wrong password | Error is shown and session is not created | High | Medium |
| TC-011 | Login | Login with unknown email | No user for email | Enter unknown email and any password | Error is shown and no session created | Medium | Medium |
| TC-012 | Login | Login with blank fields | User is on Login page | Leave inputs empty and submit | Client validation blocks submit | Medium | Low |
| TC-013 | Login | Protected route redirect | User is logged out | Open /dashboard directly | User is redirected to /login | High | High |
| TC-014 | Login | Logout behavior | User is logged in | Click Logout | User is redirected to login and protected routes are blocked | High | High |
| TC-015 | Login | Session persistence in local storage | User logs in successfully | Refresh page | User remains logged in until logout | High | Medium |
| TC-016 | Profile | View own profile | User is logged in | Open Profile page | Current profile data is displayed correctly | Medium | Medium |
| TC-017 | Profile | Update full name | User is logged in | Change full name and save | Success message appears and value persists after refresh | High | Medium |
| TC-018 | Profile | Update email to unique address | User is logged in | Change email to unused address and save | Email updates successfully | High | Medium |
| TC-019 | Profile | Update email to existing address | Another account exists | Change email to duplicate value and save | Duplicate email error is shown | High | Medium |
| TC-020 | Profile | Update password | User is logged in | Enter new valid password and save | Update succeeds and new password works on next login | High | High |
| TC-021 | Profile | Leave password empty on profile save | User is logged in | Update another field and keep password empty | Other fields save without forcing password change | Medium | Medium |
| TC-022 | Profile | Save profile with empty required name | User is logged in | Remove full name and save | Validation prevents invalid request | Medium | Low |
| TC-023 | Tasks | Create task with all fields | User is logged in | Fill title, description, priority, status, assignee and submit | Task is created and visible in task list | High | High |
| TC-024 | Tasks | Create task with only required title | User is logged in | Enter title and submit | Task is created with default values | Medium | Medium |
| TC-025 | Tasks | Create task with short title | User is logged in | Enter fewer than 3 chars and submit | Validation prevents creation | High | Medium |
| TC-026 | Tasks | Create task assigned to another existing user | Another user exists | Select another user as assignee and submit | Task shows selected assignee in list | High | Medium |
| TC-027 | Tasks | Create task without assignee | User is logged in | Leave assignee empty and submit | Task is created as unassigned | Medium | Low |
| TC-028 | Tasks | Create task with long description | User is logged in | Enter large but valid description and submit | Task saves successfully | Low | Low |
| TC-029 | Tasks | Task creation updates dashboard counts | User is on dashboard | Record current counts, create new task | Total count changes accordingly | High | High |
| TC-030 | Tasks | Edit task title | Existing task exists | Click Edit, change title, save | Updated title appears in task table | High | Medium |
| TC-031 | Tasks | Edit task priority | Existing task exists | Change priority from medium to high | Badge updates and save persists after refresh | High | Medium |
| TC-032 | Tasks | Edit task status to in progress | Existing task exists | Update status and save | Status shows in progress and dashboard count updates | High | High |
| TC-033 | Tasks | Edit task status to completed | Existing task exists | Update status to completed and save | Completed count increments | High | High |
| TC-034 | Tasks | Reassign task to another user | Existing task exists | Change assignee and save | Assignee column updates | High | Medium |
| TC-035 | Tasks | Remove assignee from task | Assigned task exists | Edit task and set assignee to unassigned | Task shows Unassigned | Medium | Low |
| TC-036 | Tasks | Cancel task editing | Existing task exists | Click Edit then Cancel | Edit form resets and task remains unchanged | Low | Low |
| TC-037 | Tasks | Delete own task | User owns a task | Click Delete on owned task | Task disappears from UI and counts update | High | High |
| TC-038 | Tasks | Delete task not owned by current user | Task owned by another user is visible | Click Delete | Operation is rejected with clear error | High | High |
| TC-039 | Tasks | List shows only related tasks | User has assigned and owned tasks | Log in as seeded user and load dashboard | Only tasks owned by or assigned to user are visible | High | Medium |
| TC-040 | Tasks | Task ordering by updated date | Multiple tasks exist | Update older task and reload list | Recently updated task appears higher in list | Medium | Low |
| TC-041 | Tasks | Open dashboard with no tasks | Use fresh user with no tasks | Login after new registration | Empty state is displayed without UI breakage | Medium | Low |
| TC-042 | Tasks | Create high priority task | User is logged in | Create task with high priority | High priority badge styling is visible | Low | Low |
| TC-043 | Tasks | Create medium priority task | User is logged in | Create task with medium priority | Medium badge styling is visible | Low | Low |
| TC-044 | Tasks | Create low priority task | User is logged in | Create task with low priority | Low badge styling is visible | Low | Low |
| TC-045 | Tasks | Update completed task back to todo | Completed task exists | Change status from completed to todo | Completed count decreases and todo count increases | Medium | Medium |
| TC-046 | Tasks | Submit task form with empty title | User is logged in | Leave title empty and submit | Browser validation blocks submit | High | Low |
| TC-047 | Tasks | Submit task with invalid assignee via API-backed UI manipulation | User is logged in | Alter request payload to invalid assignee id and submit | Backend rejects request with clear error | High | Medium |
| TC-048 | Dashboard | Dashboard stats render after login | Seeded data exists | Login and observe cards | Cards load with counts and no console-facing UI errors | High | Medium |
| TC-049 | Dashboard | Stats reflect completed tasks | Completed task exists | Compare list with stats | Completed count matches visible completed tasks | High | High |
| TC-050 | Dashboard | Stats reflect in-progress tasks | In-progress task exists | Compare list with stats | In-progress count matches visible tasks | High | High |
| TC-051 | Dashboard | Stats reflect todo tasks | Todo task exists | Compare list with stats | Todo count matches visible tasks | High | High |
| TC-052 | Dashboard | High-priority count accuracy | At least one high priority task exists | Compare list with card | Count matches tasks marked high | High | Medium |
| TC-053 | Dashboard | Refresh dashboard after CRUD actions | User performs create/edit/delete | Refresh page | Metrics and task table remain consistent | High | Medium |
| TC-054 | Security | Access user list without login | User is logged out | Call protected user list behavior from UI or direct URL | Access is blocked due to missing auth | High | High |
| TC-055 | Security | Access tasks without login | User is logged out | Open dashboard or API route via UI | Access is blocked and redirect occurs | High | High |
| TC-056 | Security | Use invalid token in local storage | User tampers token | Refresh protected page | Session fails and user cannot access protected data | High | High |
| TC-057 | Security | User updates another profile by ID | Two users exist | Attempt to call another user update via API tool | Backend returns forbidden response | High | High |
| TC-058 | Security | User deletes another profile by ID | Two users exist | Attempt delete request for another user | Backend returns forbidden response | High | High |
| TC-059 | Security | User views unrelated task details | Unrelated task exists in database | Request unrelated task by ID via API tool | Backend blocks access | High | High |
| TC-060 | Security | Assignee can edit accessible task | Current user is assignee, not owner | Update status or description | Update succeeds because assignee has edit rights | Medium | Medium |
| TC-061 | Validation | Error message clears after successful login | Failed login already performed | Login with correct credentials | Previous error disappears | Low | Low |
| TC-062 | Validation | Success message appears after task creation | User is logged in | Create task | Green confirmation notice displays | Low | Low |
| TC-063 | Validation | Success message appears after task update | Existing task exists | Edit and save | Success notice displays | Low | Low |
| TC-064 | Validation | Success message appears after profile update | User is logged in | Update profile and save | Success notice displays | Low | Low |
| TC-065 | Validation | Error shows on duplicate registration | Existing account exists | Register with duplicate email | Error text is understandable | Medium | Low |
| TC-066 | Usability | Form labels are visible and clear | App is open | Inspect register/login/task/profile forms | Labels describe expected input | Low | Low |
| TC-067 | Usability | Buttons are distinguishable | App is open | Inspect default, ghost, and delete buttons | Styles signal primary vs secondary vs destructive actions | Low | Low |
| TC-068 | Usability | Long task titles do not break layout | Existing task exists | Create task with long title | Table remains readable and scrolls if needed | Medium | Low |
| TC-069 | Usability | Long descriptions remain readable | Existing task exists | Create task with long description | Description wraps without overlap | Low | Low |
| TC-070 | Responsive | Dashboard usable on mobile width | Browser responsive mode available | Open app at narrow width | Sidebar stacks and content remains usable | Medium | Medium |
| TC-071 | Responsive | Login page usable on mobile width | Browser responsive mode available | Open login page at narrow width | Inputs/buttons remain visible and accessible | Medium | Low |
| TC-072 | Responsive | Profile page usable on tablet width | Browser responsive mode available | Resize viewport to tablet | Form adapts cleanly | Low | Low |
| TC-073 | Cross-browser | Render login page in Chrome | Chrome installed | Open app in Chrome | Layout and interactions work correctly | Medium | Medium |
| TC-074 | Cross-browser | Render login page in Firefox | Firefox installed | Open app in Firefox | Layout and interactions work correctly | Medium | Medium |
| TC-075 | Cross-browser | Render login page in Edge | Edge installed | Open app in Edge | Layout and interactions work correctly | Medium | Medium |
| TC-076 | Cross-browser | Dashboard behavior in Chrome | Logged in user exists | Execute task CRUD in Chrome | No browser-specific issues observed | Medium | Medium |
| TC-077 | Cross-browser | Dashboard behavior in Firefox | Logged in user exists | Execute task CRUD in Firefox | No browser-specific issues observed | Medium | Medium |
| TC-078 | Cross-browser | Dashboard behavior in Edge | Logged in user exists | Execute task CRUD in Edge | No browser-specific issues observed | Medium | Medium |
| TC-079 | API/UI Sync | Newly created task appears without manual refresh | User is on dashboard | Create task | Task table updates after save action | High | Medium |
| TC-080 | API/UI Sync | Updated task shows latest status | Existing task exists | Change status and save | Table updates to new value | High | Medium |
| TC-081 | API/UI Sync | Deleted task removed from list immediately | Existing task exists | Delete task | Row is removed from table | High | Medium |
| TC-082 | Data Integrity | Owner remains creator after reassignment | Existing task exists | Reassign task to another user | Owner column stays unchanged | Medium | Medium |
| TC-083 | Data Integrity | Created timestamps persist after update | Existing task exists | Edit task then inspect detail/API | Created date is unchanged | Low | Low |
| TC-084 | Data Integrity | Updated timestamp changes after edit | Existing task exists | Edit task then inspect API/database | Updated date is newer than before | Medium | Medium |
| TC-085 | Negative | Login request fails with malformed JSON via API tool | API client available | Send malformed body | Service returns validation error response | Medium | Medium |
| TC-086 | Negative | Create task fails with invalid status via API tool | Auth token available | Send unsupported status | Service returns validation error | High | Medium |
| TC-087 | Negative | Create task fails with missing token | API client available | Send POST /tasks without token | Service returns unauthorized response | High | High |
| TC-088 | Negative | Update deleted task | Task was deleted | Attempt to edit removed task via API | Service returns not found | Medium | Medium |
| TC-089 | Negative | Delete already deleted task | Task was deleted | Attempt second delete | Service returns not found | Low | Low |
| TC-090 | End-to-end | Register, login, create task, complete task, logout | System is available | Execute full happy-path scenario | All steps succeed and data persists consistently | High | High |
| TC-091 | Cross-browser | Render login page in Safari | Safari installed | Open app in Safari | Layout and interactions work correctly | Medium | Medium |
| TC-092 | Cross-browser | Dashboard behavior in Safari | Logged in user exists | Execute task CRUD in Safari | No Safari-specific visual or functional issues observed | Medium | Medium |
| TC-093 | Responsive | Dashboard usable on desktop width | Browser available | Open app at 1440px width | Sidebar, cards, and task table align correctly | Medium | Low |
| TC-094 | Responsive | Dashboard usable on tablet width | Browser available | Open app at 1024px width | Layout stacks cleanly and controls remain accessible | Medium | Medium |
| TC-095 | Responsive | Dashboard usable on small mobile width | Browser available | Open app at 390px width | Forms, buttons, and notices remain usable without overlap | Medium | Medium |
| TC-096 | Negative | Create task with unsupported priority via API tool | Auth token available | Send POST /tasks with invalid priority value | Service returns validation error with clear message | High | Medium |
| TC-097 | Negative | Access protected endpoint with expired JWT | Expired token prepared in API tool | Send GET /tasks with expired token | Service returns unauthorized response | High | High |
| TC-098 | Database | Verify user record after profile update | Existing user exists | Update profile and query users table by id | Updated fields match UI and API response | High | Medium |
| TC-099 | Database | Verify task record after status change | Existing task exists | Mark task completed and run SQL query by id | DB status matches UI and API response | High | High |
| TC-100 | Database | Verify task deletion removes row | Existing task exists | Delete task and run SQL query by id | Query returns zero rows and task is absent from UI | High | High |

## Exit Criteria Example

- All High priority tests executed.
- No open High severity defects.
- Medium severity defects reviewed and accepted or fixed.
- Regression checklist completed in at least Chrome and one secondary browser.
- API smoke collection passes for auth and task CRUD endpoints.
- Database validation completed for user profile update, task create/update/delete, and dashboard count spot checks.
