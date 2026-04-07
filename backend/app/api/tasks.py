from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.schemas.task import DashboardStats, TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def _get_task_or_404(task_id: int, db: Session) -> Task:
    task = db.scalar(
        select(Task)
        .options(joinedload(Task.owner), joinedload(Task.assignee))
        .where(Task.id == task_id)
    )
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


def _validate_assignee(assignee_id: int | None, db: Session) -> User | None:
    if assignee_id is None:
        return None
    assignee = db.get(User, assignee_id)
    if not assignee:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Assignee does not exist")
    return assignee


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    _validate_assignee(payload.assignee_id, db)
    task = Task(
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        status=payload.status,
        owner_id=current_user.id,
        assignee_id=payload.assignee_id,
    )
    db.add(task)
    db.commit()
    return _get_task_or_404(task.id, db)


@router.get("", response_model=list[TaskResponse])
def list_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    user_id: int | None = Query(default=None),
):
    stmt = (
        select(Task)
        .options(joinedload(Task.owner), joinedload(Task.assignee))
        .order_by(Task.updated_at.desc())
    )
    if user_id is not None:
        stmt = stmt.where(or_(Task.owner_id == user_id, Task.assignee_id == user_id))
    else:
        stmt = stmt.where(or_(Task.owner_id == current_user.id, Task.assignee_id == current_user.id))
    return list(db.scalars(stmt).unique())


@router.get("/dashboard/stats", response_model=DashboardStats)
def get_dashboard_stats(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    tasks = list(
        db.scalars(
            select(Task).where(or_(Task.owner_id == current_user.id, Task.assignee_id == current_user.id))
        )
    )
    return DashboardStats(
        total_tasks=len(tasks),
        completed_tasks=sum(task.status == TaskStatus.COMPLETED for task in tasks),
        in_progress_tasks=sum(task.status == TaskStatus.IN_PROGRESS for task in tasks),
        todo_tasks=sum(task.status == TaskStatus.TODO for task in tasks),
        high_priority_tasks=sum(task.priority.value == "high" for task in tasks),
    )


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = _get_task_or_404(task_id, db)
    if current_user.id not in {task.owner_id, task.assignee_id}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have access to this task")
    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = _get_task_or_404(task_id, db)
    if current_user.id not in {task.owner_id, task.assignee_id}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have access to this task")

    updates = payload.model_dump(exclude_unset=True)
    if "assignee_id" in updates:
        _validate_assignee(updates["assignee_id"], db)

    for field, value in updates.items():
        setattr(task, field, value)

    db.commit()
    return _get_task_or_404(task.id, db)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = _get_task_or_404(task_id, db)
    if current_user.id != task.owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the creator can delete this task")

    db.delete(task)
    db.commit()
