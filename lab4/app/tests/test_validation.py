import pytest
from utils import validate_password, validate_login

def test_validate_login():
    assert validate_login('admin')[0] == True
    assert validate_login('adm')[0] == False # < 5
    assert validate_login('admin!')[0] == False # invalid char

def test_validate_password():
    assert validate_password('Password123!')[0] == True
    assert validate_password('pass123!')[0] == False # no upper
    assert validate_password('PASS123!')[0] == False # no lower
    assert validate_password('Password!')[0] == False # no digit
    assert validate_password('Pass 123!')[0] == False # space
    assert validate_password('Пароль123!')[0] == True # cyrillic allowed
