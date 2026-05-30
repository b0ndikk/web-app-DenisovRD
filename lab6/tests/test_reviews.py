import pytest
from app.models import db, Course, Review

def test_course_show_reviews_empty(client):
    res = client.get('/courses/1')
    assert res.status_code == 200
    assert 'Пока нет отзывов'.encode('utf-8') in res.data

def test_add_review(client, app):
    client.post('/auth/login', data={'login': 'testuser', 'password': 'qwerty'})
    res = client.post('/courses/1/reviews', data={
        'rating': '4',
        'text': 'Good course'
    }, follow_redirects=True)
    
    assert res.status_code == 200
    assert 'Ваш отзыв успешно добавлен'.encode('utf-8') in res.data
    assert 'Good course'.encode('utf-8') in res.data
    
    with app.app_context():
        course = db.session.get(Course, 1)
        assert course.rating_sum == 4
        assert course.rating_num == 1
        assert course.rating == 4.0

def test_cannot_add_two_reviews(client, app):
    client.post('/auth/login', data={'login': 'testuser', 'password': 'qwerty'})
    client.post('/courses/1/reviews', data={
        'rating': '5',
        'text': 'First review'
    })
    
    res = client.post('/courses/1/reviews', data={
        'rating': '1',
        'text': 'Second review'
    }, follow_redirects=True)
    
    assert 'Вы уже оставили отзыв к этому курсу'.encode('utf-8') in res.data
    
    with app.app_context():
        course = db.session.get(Course, 1)
        assert course.rating_sum == 5
        assert course.rating_num == 1

def test_reviews_sorting(client, app):
    # We need multiple users to add multiple reviews
    with app.app_context():
        from app.models import User
        user2 = User(first_name='Test2', last_name='User2', login='user2')
        user2.set_password('qwerty')
        db.session.add(user2)
        db.session.commit()
        
    client.post('/auth/login', data={'login': 'testuser', 'password': 'qwerty'})
    client.post('/courses/1/reviews', data={'rating': '5', 'text': 'Excellent'})
    client.get('/auth/logout')
    
    client.post('/auth/login', data={'login': 'user2', 'password': 'qwerty'})
    client.post('/courses/1/reviews', data={'rating': '1', 'text': 'Terrible'})
    
    # default sort: newest
    res = client.get('/courses/1/reviews')
    text = res.data.decode('utf-8')
    assert text.find('Terrible') < text.find('Excellent') # 'Terrible' is newer, so it appears first

    # sort: positive
    res = client.get('/courses/1/reviews?sort=positive')
    text = res.data.decode('utf-8')
    assert text.find('Excellent') < text.find('Terrible')
    
    # sort: negative
    res = client.get('/courses/1/reviews?sort=negative')
    text = res.data.decode('utf-8')
    assert text.find('Terrible') < text.find('Excellent')
