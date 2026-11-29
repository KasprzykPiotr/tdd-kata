import pytest
from password import validate_password, is_valid_password

'''
def test_valid_password_returns_empty_list():
    assert validate_password("Abcdef1!") == []

def test_password_too_short():
    assert validate_password("Abc1!") == ["too short"]

def test_password_without_digit():
    assert validate_password("Abcdefg!") == ["no digit"]

def test_password_without_uppercase_letter():
    assert validate_password("abcdefg1!") == ["no uppercase letter"]

def test_password_without_special_character():
    assert validate_password("Abcdefg12") == ["no special character"]

def test_valid_password_returns_true():
    assert is_valid_password("Abcdefg1!") == True
'''
@pytest.mark.parametrize("password, expected",[
        ("Abc1!", "too short"),
        ("Abcdefg!", "no digit"),
        ("abcdefg!", "no uppercase letter"),
        ("Abcdefg12", "no special character")
    ])
def test_passwoerd_validation_rules(password, expected):
    assert expected in validate_password(password)



