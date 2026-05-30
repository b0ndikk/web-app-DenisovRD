import pytest

def test_index_unauth(client):
    res = client.get('/')
    assert res.status_code == 200
    assert 'Список пользователей'.encode('utf-8') in res.data
    assert b'href="/user/1"' in res.data # View link is visible
    assert b'/user/1/edit' not in res.data # Edit link is hidden
    assert b'deleteModal1' not in res.data # Delete button hidden

def test_index_auth(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.get('/')
    assert res.status_code == 200
    assert b'/user/1/edit' in res.data # Edit link visible
    assert b'deleteModal1' in res.data # Delete button visible

def test_create_user_unauth(client):
    res = client.get('/user/new', follow_redirects=True)
    assert '/login' in res.request.url

def test_create_user_auth_success(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.post('/user/new', data={
        'login': 'newuser',
        'password': 'NewUser123!',
        'last_name': 'Смирнов',
        'first_name': 'Петр',
        'middle_name': '',
        'role_id': '2'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert 'Пользователь успешно создан!'.encode('utf-8') in res.data
    assert 'Смирнов Петр'.encode('utf-8') in res.data

def test_create_user_validation_error(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.post('/user/new', data={
        'login': 'new', # Too short
        'password': 'bad', # Invalid pass
        'last_name': '', # Required
        'first_name': '', # Required
    })
    assert res.status_code == 200
    assert 'Пожалуйста, исправьте ошибки в форме'.encode('utf-8') in res.data
    assert b'is-invalid' in res.data

def test_edit_user(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.post('/user/1/edit', data={
        'last_name': 'Иванов-Обновленный',
        'first_name': 'Иван',
        'middle_name': '',
        'role_id': '1'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert 'Данные пользователя успешно обновлены!'.encode('utf-8') in res.data
    assert 'Иванов-Обновленный'.encode('utf-8') in res.data

def test_delete_user(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    # create user first to delete
    client.post('/user/new', data={
        'login': 'tobedeleted',
        'password': 'ToBeDeleted123!',
        'last_name': 'Delete',
        'first_name': 'Me',
    })
    
    res = client.post('/user/2/delete', follow_redirects=True)
    assert res.status_code == 200
    assert 'Пользователь успешно удален!'.encode('utf-8') in res.data
    assert b'tobedeleted' not in res.data
