from flask import Blueprint, render_template, send_from_directory, current_app, abort, request, make_response, redirect, url_for, session, flash
from flask_login import login_required
from app.repositories import CategoryRepository, ImageRepository
from app.models import db
import random
from functools import lru_cache
from faker import Faker

fake = Faker()

images_ids = ['7d4e9175-95ea-4c5f-8be5-92a6b708bb3c',
              '2d2ab7df-cdbc-48a8-a936-35bba702def5',
              '6e12f3de-d5fd-4ebb-855b-8cbc485278b7',
              'afc2cfe7-5cac-4b80-9b9a-d5c65ef0c728',
              'cab5b7f2-774e-4884-a200-0c0180fa777f']

def generate_comments(replies=True):
    comments = []
    for _ in range(random.randint(1, 3)):
        comment = { 'author': fake.name(), 'text': fake.text() }
        if replies:
            comment['replies'] = generate_comments(replies=False)
        comments.append(comment)
    return comments

def generate_post(i):
    return {
        'title': 'Заголовок поста',
        'text': fake.paragraph(nb_sentences=100),
        'author': fake.name(),
        'date': fake.date_time_between(start_date='-2y', end_date='now'),
        'image_id': f'{images_ids[i % len(images_ids)]}.jpg',
        'comments': generate_comments()
    }

@lru_cache
def posts_list():
    return sorted([generate_post(i) for i in range(5)], key=lambda p: p['date'], reverse=True)

def validate_phone(phone_input):
    if not phone_input:
        return False, "Недопустимый ввод. В номере телефона встречаются недопустимые символы.", None
    
    allowed_chars = set("0123456789 ()-.+")
    if any(c not in allowed_chars for c in phone_input):
        return False, "Недопустимый ввод. В номере телефона встречаются недопустимые символы.", None
    
    digits = "".join(c for c in phone_input if c.isdigit())
    
    stripped_for_prefix = phone_input.lstrip(" ()-.")
    starts_with_plus_7 = stripped_for_prefix.startswith("+7")
    starts_with_8 = stripped_for_prefix.startswith("8")
    
    if starts_with_plus_7 or starts_with_8:
        expected_len = 11
    else:
        expected_len = 10

    if len(digits) != expected_len:
        return False, "Недопустимый ввод. Неверное количество цифр.", None

    if expected_len == 11:
        core_digits = digits[1:]
    else:
        core_digits = digits
        
    formatted = f"8-{core_digits[0:3]}-{core_digits[3:6]}-{core_digits[6:8]}-{core_digits[8:10]}"
    return True, "", formatted

category_repository = CategoryRepository(db)
image_repository = ImageRepository(db)

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    categories = category_repository.get_all_categories()
    return render_template(
        'index.html',
        categories=categories,
    )

@bp.route('/images/<image_id>')
def image(image_id):
    img = image_repository.get_by_id(image_id)
    if img is None:
        abort(404)
    return send_from_directory(current_app.config['UPLOAD_FOLDER'],
                               img.storage_filename)

@bp.route('/posts')
def posts():
    return render_template('main/posts.html', title='Посты', posts=posts_list())

@bp.route('/posts/<int:index>')
def post(index):
    try:
        p = posts_list()[index]
    except IndexError:
        abort(404)
    return render_template('main/post.html', title=p['title'], post=p)

@bp.route('/url_params')
def url_params():
    return render_template('main/params.html')

@bp.route('/headers')
def headers():
    return render_template('main/headers.html')

@bp.route('/cookies', methods=['GET', 'POST'])
def cookies():
    has_cookie = 'my_cookie' in request.cookies
    if request.method == 'POST':
        response = make_response(redirect(url_for('main.cookies')))
        if has_cookie:
            response.delete_cookie('my_cookie')
        else:
            response.set_cookie('my_cookie', 'some_value')
        return response
    return render_template('main/cookies.html', has_cookie=has_cookie)

@bp.route('/form_params', methods=['GET', 'POST'])
def form_params():
    return render_template('main/form_params.html')

@bp.route('/phone', methods=['GET', 'POST'])
def phone():
    error_message = None
    formatted_number = None
    phone_input = ""
    is_invalid = False
    
    if request.method == 'POST':
        phone_input = request.form.get('phone', '')
        is_valid, error, formatted = validate_phone(phone_input)
        if not is_valid:
            is_invalid = True
            error_message = error
        else:
            formatted_number = formatted
            
    return render_template('main/phone.html', 
                           phone_input=phone_input, 
                           is_invalid=is_invalid, 
                           error_message=error_message, 
                           formatted_number=formatted_number)

@bp.route('/counter')
def counter():
    session['visits'] = session.get('visits', 0) + 1
    return render_template('main/counter.html', visits=session['visits'])

@bp.route('/secret')
@login_required
def secret():
    return render_template('main/secret.html')
