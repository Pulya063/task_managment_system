from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task, TaskPriority, TaskStatus
from app.models.user import User
from app.services.auth import hash_password


def seed_demo_data(db: Session) -> None:
    if db.scalar(select(User).limit(1)):
        return

    users = [
        User(
            full_name="Alice QA",
            email="alice.qa@example.com",
            password_hash=hash_password("Password123"),
            job_title="Junior QA Engineer",
            bio="Focuses on API validation, exploratory testing, and regression checks.",
        ),
        User(
            full_name="Mark Dev",
            email="mark.dev@example.com",
            password_hash=hash_password("Password123"),
            job_title="Backend Developer",
            bio="Owns task APIs and database migrations.",
        ),
        User(
            full_name="Nina PM",
            email="nina.pm@example.com",
            password_hash=hash_password("Password123"),
            job_title="Product Manager",
            bio="Tracks sprint health and delivery risks.",
        ),
    ]
    db.add_all(users)
    db.flush()

    tasks = [
        Task(
            title="Prepare smoke test checklist",
            description="Review login, dashboard, and task CRUD before sprint demo.",
            priority=TaskPriority.HIGH,
            status=TaskStatus.IN_PROGRESS,
            owner_id=users[0].id,
            assignee_id=users[0].id,
        ),
        Task(
            title="Fix 401 on expired token",
            description="Backend should return a consistent auth error for expired JWT tokens.",
            priority=TaskPriority.HIGH,
            status=TaskStatus.TODO,
            owner_id=users[1].id,
            assignee_id=users[1].id,
        ),
        Task(
            title="Validate dashboard metrics",
            description="Confirm counts match database records after task status changes.",
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.COMPLETED,
            owner_id=users[2].id,
            assignee_id=users[0].id,
        ),
    ]
    db.add_all(tasks)
    db.commit()
