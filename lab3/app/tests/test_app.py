import pytest
from flask import session

def test_counter_works_correctly(client):
    """Счётчик посещений работает корректно и для каждого пользователя выводит своё значение."""
    with client:
        # User 1 visits
        res1 = client.get('/counter')
        assert b'1' in res1.data
        res2 = client.get('/counter')
        assert b'2' in res2.data
        
    # Another client session should start at 1
    # We can simulate this by clearing cookies or using another client instance
    # But since client persists cookies, let's clear them
    client.delete_cookie('session')
    
    with client:
        res_new = client.get('/counter')
        assert b'1' in res_new.data

def test_auth_success_redirect_and_message(client):
    """После успешной аутентификации пользователь перенаправляется на главную страницу, ему показывается соответствующее сообщение."""
    res = client.post('/login', data={'username': 'user', 'password': 'qwerty'}, follow_redirects=True)
    assert res.status_code == 200
    assert 'Успешный вход в систему!'.encode('utf-8') in res.data
    # Should be on index
    assert b'index.html' not in res.data # Just a check to see if it's not crashing
    assert 'Главная страница'.encode('utf-8') in res.data

def test_auth_fail_stays_and_message(client):
    """После неудачной попытки аутентификации пользователь остаётся на той же странице, ему показывается сообщение об ошибке."""
    res = client.post('/login', data={'username': 'user', 'password': 'wrongpassword'})
    assert res.status_code == 200 # Still on login page
    assert 'Неверно введены логин или пароль.'.encode('utf-8') in res.data
    assert b'username' in res.data # The form is still there

def test_auth_user_can_access_secret(client):
    """Аутентифицированный пользователь имеет доступ к секретной странице."""
    client.post('/login', data={'username': 'user', 'password': 'qwerty'})
    res = client.get('/secret')
    assert res.status_code == 200
    assert 'Секретная страница'.encode('utf-8') in res.data

def test_unauth_user_redirected_from_secret(client):
    """Неаутентифицированный пользователь при попытке доступа к секретной странице перенаправляется на страницу аутентификации с сообщением."""
    res = client.get('/secret', follow_redirects=True)
    assert res.status_code == 200
    # Should be redirected to login
    assert b'username' in res.data
    assert 'Для доступа к запрашиваемой странице необходимо пройти процедуру аутентификации.'.encode('utf-8') in res.data

def test_auth_after_secret_attempt_redirects_to_secret(client):
    """При аутентификации после неудачной попытки доступа к секретной странице пользователь автоматически перенаправляется на секретную страницу."""
    # Attempt secret
    res1 = client.get('/secret')
    assert res1.status_code == 302
    assert '/login?next=%2Fsecret' in res1.headers['Location']
    
    # Login with next parameter
    res2 = client.post('/login?next=%2Fsecret', data={'username': 'user', 'password': 'qwerty'}, follow_redirects=True)
    assert res2.status_code == 200
    assert 'Секретная страница'.encode('utf-8') in res2.data

def test_remember_me_cookie_set(client):
    """Параметр "Запомнить меня" работает корректно (устанавливается remember_token)."""
    res = client.post('/login', data={'username': 'user', 'password': 'qwerty', 'remember': 'on'})
    assert res.status_code == 302
    cookies = res.headers.get_all('Set-Cookie')
    remember_cookie_present = any('remember_token' in c for c in cookies)
    assert remember_cookie_present

def test_remember_me_cookie_not_set(client):
    """Если чекбокс 'Запомнить меня' не отмечен, remember_token не устанавливается."""
    res = client.post('/login', data={'username': 'user', 'password': 'qwerty'})
    assert res.status_code == 302
    cookies = res.headers.get_all('Set-Cookie')
    remember_cookie_present = any('remember_token' in c for c in cookies)
    assert not remember_cookie_present

def test_navbar_unauth(client):
    """В навбаре корректно показываются/скрываются ссылки для неаутентифицированного пользователя."""
    res = client.get('/')
    assert b'href="/login"' in res.data
    assert b'href="/secret"' not in res.data
    assert b'href="/logout"' not in res.data

def test_navbar_auth(client):
    """В навбаре корректно показываются/скрываются ссылки для аутентифицированного пользователя."""
    client.post('/login', data={'username': 'user', 'password': 'qwerty'})
    res = client.get('/')
    assert b'href="/secret"' in res.data
    assert b'href="/logout"' in res.data
    assert b'href="/login"' not in res.data
    assert b'user' in res.data

def test_logout(client):
    """Тест логаута."""
    client.post('/login', data={'username': 'user', 'password': 'qwerty'})
    res = client.get('/logout', follow_redirects=True)
    assert res.status_code == 200
    assert 'Вы вышли из системы.'.encode('utf-8') in res.data
    assert b'href="/login"' in res.data
