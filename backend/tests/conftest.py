from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.dependencies import get_current_user
from app.db.session import Base, get_db
from app.main import create_app
from app.models.user import User
from app.services.auth import hash_password

TEST_DB = "sqlite://"

db_engine = create_engine(
    TEST_DB,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestSession = sessionmaker(bind=db_engine, autoflush=False, autocommit=False)


@pytest.fixture(autouse=True)
def reset_db() -> Generator[None, None, None]:
    Base.metadata.drop_all(bind=db_engine)
    Base.metadata.create_all(bind=db_engine)
    yield
    Base.metadata.drop_all(bind=db_engine)


@pytest.fixture
def db_stuff() -> Generator:
    one_db = TestSession()
    try:
        yield one_db
    finally:
        one_db.close()


@pytest.fixture
def app():
    the_app = create_app(enable_lifespan=False)

    def get_test_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    the_app.dependency_overrides[get_db] = get_test_db
    return the_app


@pytest.fixture
def client(app) -> Generator[TestClient, None, None]:
    with TestClient(app) as test_guy:
        yield test_guy


@pytest.fixture
def main_user(db_stuff):
    guy = User(
        full_name="Test User",
        email="test.user@example.com",
        password_hash=hash_password("Password123"),
        job_title="QA Engineer",
        bio="Fixture user",
    )
    db_stuff.add(guy)
    db_stuff.commit()
    db_stuff.refresh(guy)
    return guy


@pytest.fixture
def other_user(db_stuff):
    guy = User(
        full_name="Second User",
        email="second.user@example.com",
        password_hash=hash_password("Password123"),
        job_title="Developer",
        bio="Second fixture user",
    )
    db_stuff.add(guy)
    db_stuff.commit()
    db_stuff.refresh(guy)
    return guy


@pytest.fixture
def login_head(client, main_user):
    login_answer = client.post(
        "/users/login",
        json={"email": main_user.email, "password": "Password123"},
    )
    token = login_answer.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def other_login_head(client, other_user):
    login_answer = client.post(
        "/users/login",
        json={"email": other_user.email, "password": "Password123"},
    )
    token = login_answer.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def fake_logged_user(app, main_user):
    # handy when we just want a logged user fast
    app.dependency_overrides[get_current_user] = lambda: main_user
    yield
    app.dependency_overrides.pop(get_current_user, None)
