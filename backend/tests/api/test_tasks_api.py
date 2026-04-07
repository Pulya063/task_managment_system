from sqlalchemy import select

from app.models.task import Task, TaskPriority, TaskStatus


def make_task(db_stuff, owner_id, assignee_id=None, title="Task from fixture"):
    thing = Task(
        title=title,
        description="Fixture task",
        priority=TaskPriority.MEDIUM,
        status=TaskStatus.TODO,
        owner_id=owner_id,
        assignee_id=assignee_id,
    )
    db_stuff.add(thing)
    db_stuff.commit()
    db_stuff.refresh(thing)
    return thing


def test_making_task_saves_it_for_real(client, login_head, main_user, other_user, db_stuff):
    answer = client.post(
        "/tasks",
        headers=login_head,
        json={
            "title": "API created task",
            "description": "Created in API test",
            "priority": "high",
            "status": "todo",
            "assignee_id": other_user.id,
        },
    )

    assert answer.status_code == 201
    data = answer.json()
    assert data["title"] == "API created task"
    assert data["priority"] == "high"
    assert data["assignee"]["id"] == other_user.id

    saved_thing = db_stuff.scalar(select(Task).where(Task.title == "API created task"))
    assert saved_thing is not None
    assert saved_thing.owner_id == main_user.id


def test_making_task_fails_if_assignee_is_fake(client, login_head):
    answer = client.post(
        "/tasks",
        headers=login_head,
        json={
            "title": "Invalid assignee task",
            "description": "No such assignee",
            "priority": "low",
            "status": "todo",
            "assignee_id": 999,
        },
    )

    assert answer.status_code == 400
    assert answer.json()["detail"] == "Assignee does not exist"


def test_task_list_only_shows_your_own_and_assigned_stuff(client, login_head, main_user, other_user, db_stuff):
    make_task(db_stuff, owner_id=main_user.id, assignee_id=None, title="Owned task")
    make_task(db_stuff, owner_id=other_user.id, assignee_id=main_user.id, title="Assigned task")
    make_task(db_stuff, owner_id=other_user.id, assignee_id=None, title="Hidden task")

    answer = client.get("/tasks", headers=login_head)

    assert answer.status_code == 200
    task_names = [item["title"] for item in answer.json()]
    assert "Owned task" in task_names
    assert "Assigned task" in task_names
    assert "Hidden task" not in task_names


def test_random_person_cannot_open_someone_else_task(client, other_login_head, main_user, db_stuff):
    thing = make_task(db_stuff, owner_id=main_user.id, assignee_id=main_user.id)

    answer = client.get(f"/tasks/{thing.id}", headers=other_login_head)

    assert answer.status_code == 403
    assert answer.json()["detail"] == "You do not have access to this task"


def test_assigned_person_can_update_task_status(client, other_login_head, main_user, other_user, db_stuff):
    thing = make_task(db_stuff, owner_id=main_user.id, assignee_id=other_user.id)

    answer = client.put(
        f"/tasks/{thing.id}",
        headers=other_login_head,
        json={"status": "completed"},
    )

    assert answer.status_code == 200
    assert answer.json()["status"] == "completed"


def test_only_owner_can_delete_task(client, login_head, other_login_head, main_user, other_user, db_stuff):
    thing = make_task(db_stuff, owner_id=main_user.id, assignee_id=other_user.id)

    no_way = client.delete(f"/tasks/{thing.id}", headers=other_login_head)
    assert no_way.status_code == 403
    assert no_way.json()["detail"] == "Only the creator can delete this task"

    yep = client.delete(f"/tasks/{thing.id}", headers=login_head)
    assert yep.status_code == 204
    assert db_stuff.get(Task, thing.id) is None


def test_dashboard_numbers_match_whats_in_db(client, login_head, main_user, other_user, db_stuff):
    stuff = [
        Task(
            title="Todo high",
            description="",
            priority=TaskPriority.HIGH,
            status=TaskStatus.TODO,
            owner_id=main_user.id,
            assignee_id=main_user.id,
        ),
        Task(
            title="In progress",
            description="",
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.IN_PROGRESS,
            owner_id=other_user.id,
            assignee_id=main_user.id,
        ),
        Task(
            title="Completed",
            description="",
            priority=TaskPriority.LOW,
            status=TaskStatus.COMPLETED,
            owner_id=main_user.id,
            assignee_id=None,
        ),
    ]
    # just dropping a few tasks in so the numbers have something to count
    db_stuff.add_all(stuff)
    db_stuff.commit()

    answer = client.get("/tasks/dashboard/stats", headers=login_head)

    assert answer.status_code == 200
    assert answer.json() == {
        "total_tasks": 3,
        "completed_tasks": 1,
        "in_progress_tasks": 1,
        "todo_tasks": 1,
        "high_priority_tasks": 1,
    }
