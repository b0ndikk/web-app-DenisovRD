import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app as flask_app
from models import db, User, Role

@pytest.fixture
def app():
    flask_app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": False
    })

    with flask_app.app_context():
        db.drop_all()
        db.create_all()
        # Create roles and admin
        role1 = Role(name='Администратор')
        role2 = Role(name='Пользователь')
        db.session.add_all([role1, role2])
        
        admin = User(login='admin', last_name='Иванов', first_name='Иван', role_id=1)
        admin.set_password('Admin123!')
        
        user1 = User(login='user1', last_name='Петров', first_name='Петр', role_id=2)
        user1.set_password('User123!')
        
        db.session.add_all([admin, user1])
        db.session.commit()

        yield flask_app
        
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def init_db(app):
    pass
