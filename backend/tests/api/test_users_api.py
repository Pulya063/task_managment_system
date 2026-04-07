from sqlalchemy import select

from app.models.user import User


def test_register_makes_a_new_person(client, db_stuff):
    answer = client.post(
        "/users/register",
        json={
            "full_name": "Registered User",
            "email": "registered.user@example.com",
            "password": "Password123",
            "job_title": "QA Intern",
            "bio": "New account",
        },
    )

    assert answer.status_code == 201
    data = answer.json()
    assert data["email"] == "registered.user@example.com"
    assert "password" not in data

    saved_guy = db_stuff.scalar(select(User).where(User.email == "registered.user@example.com"))
    assert saved_guy is not None
    assert saved_guy.full_name == "Registered User"


def test_register_blocks_same_email_twice(client, main_user):
    answer = client.post(
        "/users/register",
        json={
            "full_name": "Duplicate User",
            "email": main_user.email,
            "password": "Password123",
            "job_title": "QA Engineer",
            "bio": "Duplicate",
        },
    )

    assert answer.status_code == 409
    assert answer.json()["detail"] == "User with this email already exists"


def test_login_gives_back_token(client, main_user):
    answer = client.post(
        "/users/login",
        json={"email": main_user.email, "password": "Password123"},
    )

    assert answer.status_code == 200
    data = answer.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]


def test_login_says_no_to_bad_password(client, main_user):
    answer = client.post(
        "/users/login",
        json={"email": main_user.email, "password": "wrong"},
    )

    assert answer.status_code == 401
    assert answer.json()["detail"] == "Invalid email or password"


def test_profile_page_needs_login(client, main_user):
    answer = client.get(f"/users/{main_user.id}")

    assert answer.status_code == 401


def test_profile_owner_can_change_their_stuff(client, main_user, login_head):
    answer = client.put(
        f"/users/{main_user.id}",
        headers=login_head,
        json={"full_name": "Updated Name", "job_title": "Middle QA Engineer"},
    )

    assert answer.status_code == 200
    data = answer.json()
    assert data["full_name"] == "Updated Name"
    assert data["job_title"] == "Middle QA Engineer"


def test_other_person_cannot_edit_your_profile(client, main_user, other_login_head):
    answer = client.put(
        f"/users/{main_user.id}",
        headers=other_login_head,
        json={"full_name": "Hacker Name"},
    )

    assert answer.status_code == 403
    assert answer.json()["detail"] == "You can only update your own profile"


def test_delete_really_removes_your_profile(client, main_user, login_head, db_stuff):
    answer = client.delete(f"/users/{main_user.id}", headers=login_head)

    assert answer.status_code == 204
    gone_guy = db_stuff.get(User, main_user.id)
    assert gone_guy is None
