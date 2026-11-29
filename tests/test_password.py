import pytest

from password import *

def test_valid_password_returns_empty():
    assert validate_password("Abcdef1!") == []

def test_password_too_short():
    assert validate_password("Abc1!") == ["too short"]