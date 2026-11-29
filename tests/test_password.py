import pytest

from password import validate_password, is_valid_password

def test_valid_password_returns_empty():
    assert validate_password("Abcdef1!") == []

def test_password_too_short():
    assert validate_password("Abc1!") == ["too short"]

def test_no_digits_in_password():
    assert validate_password("Abcdefg!") == ["no digit"]

def test_no_special_chars_in_password():
    assert validate_password("Abcdef11") == ["no special char"]

def test_valid_password_return_true():
    assert is_valid_password("Abcdef!1") == True



