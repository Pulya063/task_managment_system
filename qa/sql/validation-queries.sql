-- Validate seeded users
SELECT id, full_name, email, job_title
FROM users
ORDER BY id;

-- Validate new user creation
SELECT *
FROM users
WHERE email = 'test@example.com';

-- Validate task creation
SELECT id, title, priority, status, owner_id, assignee_id
FROM tasks
WHERE title = 'Test Task';

-- Validate task assignment
SELECT t.id, t.title, u.full_name AS assignee_name
FROM tasks t
LEFT JOIN users u ON u.id = t.assignee_id
WHERE t.id = 1;

-- Validate task update
SELECT id, title, status, priority, updated_at
FROM tasks
WHERE id = 1;

-- Validate dashboard counts for a specific user
SELECT
  COUNT(*) AS total_tasks,
  COUNT(*) FILTER (WHERE status = 'COMPLETED') AS completed_tasks,
  COUNT(*) FILTER (WHERE status = 'IN_PROGRESS') AS in_progress_tasks,
  COUNT(*) FILTER (WHERE status = 'TODO') AS todo_tasks,
  COUNT(*) FILTER (WHERE priority = 'HIGH') AS high_priority_tasks
FROM tasks
WHERE owner_id = 1 OR assignee_id = 1;

-- Validate task deletion
SELECT *
FROM tasks
WHERE id = 10;
