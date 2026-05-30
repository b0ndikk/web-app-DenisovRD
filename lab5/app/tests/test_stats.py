import pytest
from models import VisitLog

def test_visit_logged(client, app):
    # Make a request to index
    client.get('/')
    with app.app_context():
        logs = VisitLog.query.all()
        assert len(logs) > 0
        assert logs[-1].path == '/'

def test_logs_access_unauth(client):
    res = client.get('/logs/', follow_redirects=True)
    assert '/login' in res.request.url

def test_logs_access_admin(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    res = client.get('/logs/')
    assert res.status_code == 200
    assert 'Журнал посещений'.encode('utf-8') in res.data
    
def test_logs_access_user(client):
    client.post('/login', data={'login': 'user1', 'password': 'User123!'})
    res = client.get('/logs/')
    assert res.status_code == 200
    assert 'Журнал посещений'.encode('utf-8') in res.data
    
def test_export_csv_pages(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    client.get('/') # Generate some log
    res = client.get('/logs/pages/csv')
    assert res.status_code == 200
    assert res.headers['Content-disposition'] == "attachment; filename=pages_stats.csv"
    assert res.mimetype == 'text/csv'
    
def test_export_csv_users(client):
    client.post('/login', data={'login': 'admin', 'password': 'Admin123!'})
    client.get('/')
    res = client.get('/logs/users/csv')
    assert res.status_code == 200
    assert res.headers['Content-disposition'] == "attachment; filename=users_stats.csv"
    assert res.mimetype == 'text/csv'

def test_user_cannot_edit_others(client):
    client.post('/login', data={'login': 'user1', 'password': 'User123!'})
    # user1 tries to edit admin (id=1)
    res = client.get('/user/1/edit', follow_redirects=True)
    assert 'У вас недостаточно прав'.encode('utf-8') in res.data

def test_user_can_edit_self(client):
    client.post('/login', data={'login': 'user1', 'password': 'User123!'})
    # user1 tries to edit user1 (id=2)
    res = client.get('/user/2/edit')
    assert res.status_code == 200
    assert 'Редактирование пользователя'.encode('utf-8') in res.data
