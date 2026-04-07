from fastapi import HTTPException

from app.services.auth import create_access_token, decode_token, hash_password, verify_password


def test_password_gets_scrambled_not_saved_plain():
    word = "Password123"

    locked_word = hash_password(word)

    assert locked_word != word
    assert verify_password(word, locked_word) is True


def test_wrong_password_does_not_get_in():
    locked_word = hash_password("Password123")

    assert verify_password("WrongPassword", locked_word) is False


def test_token_can_go_out_and_come_back():
    token_text = create_access_token("42")

    stuff_inside = decode_token(token_text)

    assert stuff_inside["sub"] == "42"
    assert "exp" in stuff_inside


def test_bad_token_blows_up():
    try:
        decode_token("invalid.token.value")
    except HTTPException as problem:
        assert problem.status_code == 401
        assert problem.detail == "Invalid authentication token"
    else:
        raise AssertionError("Expected HTTPException for invalid token")
