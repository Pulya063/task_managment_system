from sqlalchemy import text


def test_task_flow_matches_whats_saved_in_db(client, login_head, db_stuff):
    made_it = client.post(
        "/tasks",
        headers=login_head,
        json={
            "title": "DB consistency task",
            "description": "Create and update me",
            "priority": "medium",
            "status": "todo",
            "assignee_id": None,
        },
    )
    assert made_it.status_code == 201
    task_id = made_it.json()["id"]

    first_row = db_stuff.execute(
        text("SELECT title, status, priority FROM tasks WHERE id = :task_id"),
        {"task_id": task_id},
    ).mappings().one()
    assert first_row["title"] == "DB consistency task"
    assert first_row["status"] == "TODO"
    assert first_row["priority"] == "MEDIUM"

    changed_it = client.put(
        f"/tasks/{task_id}",
        headers=login_head,
        json={"status": "completed", "priority": "high"},
    )
    assert changed_it.status_code == 200

    changed_row = db_stuff.execute(
        text("SELECT status, priority FROM tasks WHERE id = :task_id"),
        {"task_id": task_id},
    ).mappings().one()
    assert changed_row["status"] == "COMPLETED"
    assert changed_row["priority"] == "HIGH"

    removed_it = client.delete(f"/tasks/{task_id}", headers=login_head)
    assert removed_it.status_code == 204

    last_check = db_stuff.execute(
        text("SELECT COUNT(*) AS total FROM tasks WHERE id = :task_id"),
        {"task_id": task_id},
    ).mappings().one()
    assert last_check["total"] == 0


def test_profile_update_really_hits_db_too(client, login_head, main_user, db_stuff):
    answer = client.put(
        f"/users/{main_user.id}",
        headers=login_head,
        json={
            "full_name": "DB Updated User",
            "job_title": "Senior QA Engineer",
            "bio": "Updated through integration test",
        },
    )

    assert answer.status_code == 200

    row = db_stuff.execute(
        text("SELECT full_name, job_title, bio FROM users WHERE id = :user_id"),
        {"user_id": main_user.id},
    ).mappings().one()
    assert row["full_name"] == "DB Updated User"
    assert row["job_title"] == "Senior QA Engineer"
    assert row["bio"] == "Updated through integration test"
