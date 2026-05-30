import pytest
from flask import url_for

def test_login_success(client):
    res = client.post('/login', data={'login': 'admin', 'password': 'Admin123!'}, follow_redirects=True)
    assert res.status_code == 200
    assert 'Успешный вход'.encode('utf-8') in res.data
    assert b'logout' in res.data

def test_login_fail(client):
    res = client.post('/login', data={'login': 'admin', 'password': 'WrongPassword1!'}, follow_redirects=True)
    assert res.status_code == 200
    assert 'Неверные логин или пароль'.encode('utf-8') in res.data

def test_change_password(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.post('/change_password', data={
        'old_password': 'Admin123!',
        'new_password': 'NewPassword123!',
        'repeat_password': 'NewPassword123!'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert 'Пароль успешно изменён'.encode('utf-8') in res.data

def test_change_password_mismatch(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.post('/change_password', data={
        'old_password': 'Admin123!',
        'new_password': 'NewPassword123!',
        'repeat_password': 'DifferentPassword123!'
    })
    assert res.status_code == 200
    assert 'Пароли не совпадают'.encode('utf-8') in res.data
