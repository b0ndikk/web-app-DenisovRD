import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app
from app.models import db, User, Course, Category, Image
from werkzeug.datastructures import FileStorage
from io import BytesIO

@pytest.fixture
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": False
    })

    with app.app_context():
        db.create_all()
        # Add basic test data
        category = Category(name='Test Category')
        db.session.add(category)
        
        user = User(first_name='Test', last_name='User', login='testuser')
        user.set_password('qwerty')
        db.session.add(user)
        
        img = Image(id='testimg', file_name='test.jpg', mime_type='image/jpeg', md5_hash='12345')
        db.session.add(img)
        db.session.commit()
        
        course = Course(
            name='Test Course', short_desc='Short', full_desc='Full',
            category_id=category.id, author_id=user.id, background_image_id=img.id
        )
        db.session.add(course)
        db.session.commit()

        yield app
        
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()
