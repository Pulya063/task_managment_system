import pytest
from fastapi import HTTPException

from app.api.tasks import _get_task_or_404, _validate_assignee
from app.models.task import Task, TaskPriority, TaskStatus


def test_assignee_check_gives_back_the_right_person(db_stuff, other_user):
    person = _validate_assignee(other_user.id, db_stuff)

    assert person.id == other_user.id
    assert person.email == "second.user@example.com"


def test_assignee_check_is_ok_with_none(db_stuff):
    assert _validate_assignee(None, db_stuff) is None


def test_assignee_check_complains_for_missing_person(db_stuff):
    with pytest.raises(HTTPException) as problem:
        _validate_assignee(999, db_stuff)

    assert problem.value.status_code == 400
    assert problem.value.detail == "Assignee does not exist"


def test_task_lookup_finds_real_task(db_stuff, main_user):
    one_task = Task(
        title="Existing task",
        description="Task description",
        priority=TaskPriority.HIGH,
        status=TaskStatus.TODO,
        owner_id=main_user.id,
        assignee_id=main_user.id,
    )
    db_stuff.add(one_task)
    db_stuff.commit()
    db_stuff.refresh(one_task)

    found = _get_task_or_404(one_task.id, db_stuff)

    assert found.id == one_task.id
    assert found.owner_id == main_user.id


def test_task_lookup_complains_for_missing_one(db_stuff):
    with pytest.raises(HTTPException) as problem:
        _get_task_or_404(999, db_stuff)

    assert problem.value.status_code == 404
    assert problem.value.detail == "Task not found"
