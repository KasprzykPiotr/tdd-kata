import pytest

from password import *

def test_valid_password_returns_empty():
    assert validate_password("Abcdef1!") == []