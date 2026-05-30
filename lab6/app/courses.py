from flask import Blueprint, render_template, request, flash, redirect, url_for, abort
from flask_login import login_required, current_user
from sqlalchemy.exc import IntegrityError

from app.models import db
from app.repositories import CourseRepository, UserRepository, CategoryRepository, ImageRepository
from app.models import Review
from sqlalchemy import desc

user_repository = UserRepository(db)
course_repository = CourseRepository(db)
category_repository = CategoryRepository(db)
image_repository = ImageRepository(db)

bp = Blueprint('courses', __name__, url_prefix='/courses')

COURSE_PARAMS = [
    'author_id', 'name', 'category_id', 'short_desc', 'full_desc'
]

def params():
    return { p: request.form.get(p) or None for p in COURSE_PARAMS }

def search_params():
    return {
        'name': request.args.get('name'),
        'category_ids': [x for x in request.args.getlist('category_ids') if x],
    }

@bp.route('/')
def index():
    pagination = course_repository.get_pagination_info(**search_params())
    courses = course_repository.get_all_courses(pagination=pagination)
    categories = category_repository.get_all_categories()
    return render_template('courses/index.html',
                           courses=courses,
                           categories=categories,
                           pagination=pagination,
                           search_params=search_params())

@bp.route('/new')
@login_required
def new():
    course = course_repository.new_course()
    categories = category_repository.get_all_categories()
    users = user_repository.get_all_users()
    return render_template('courses/new.html',
                           categories=categories,
                           users=users,
                           course=course)

@bp.route('/create', methods=['POST'])
@login_required
def create():
    f = request.files.get('background_img')
    img = None
    course = None
    
    # Серверная валидация обязательных полей
    p = params()
    errors = []
    if not p.get('name'):
        errors.append('Название курса обязательно')
    if not p.get('short_desc'):
        errors.append('Краткое описание обязательно')
    if not p.get('full_desc'):
        errors.append('Полное описание обязательно')
    if not p.get('category_id'):
        errors.append('Категория обязательна')
        
    if errors:
        flash('Пожалуйста, заполните все обязательные поля: ' + ', '.join(errors), 'danger')
        categories = category_repository.get_all_categories()
        users = user_repository.get_all_users()
        return render_template('courses/new.html',
                               categories=categories,
                               users=users,
                               course=p)

    try:
        if f and f.filename:
            img = image_repository.add_image(f)

        image_id = img.id if img else None
        course = course_repository.add_course(**p, background_image_id=image_id)
    except IntegrityError as err:
        flash(f'Возникла ошибка при записи данных в БД. Проверьте корректность введённых данных.', 'danger')
        categories = category_repository.get_all_categories()
        users = user_repository.get_all_users()
        return render_template('courses/new.html',
                            categories=categories,
                            users=users,
                            course=p)

    flash(f'Курс {course.name} был успешно добавлен!', 'success')
    return redirect(url_for('courses.index'))

@bp.route('/<int:course_id>')
def show(course_id):
    course = course_repository.get_course_by_id(course_id)
    if course is None:
        abort(404)
        
    reviews = db.session.query(Review).filter_by(course_id=course_id).order_by(desc(Review.created_at)).limit(5).all()
    user_review = None
    if current_user.is_authenticated:
        user_review = db.session.query(Review).filter_by(course_id=course_id, user_id=current_user.id).first()
        
    return render_template('courses/show.html', course=course, reviews=reviews, user_review=user_review)

@bp.route('/<int:course_id>/reviews')
def reviews(course_id):
    course = course_repository.get_course_by_id(course_id)
    if course is None:
        abort(404)
        
    page = request.args.get('page', 1, type=int)
    sort_by = request.args.get('sort', 'newest')
    
    query = db.session.query(Review).filter_by(course_id=course_id)
    
    if sort_by == 'positive':
        query = query.order_by(desc(Review.rating), desc(Review.created_at))
    elif sort_by == 'negative':
        query = query.order_by(Review.rating, desc(Review.created_at))
    else:
        query = query.order_by(desc(Review.created_at))
        
    pagination = query.paginate(page=page, per_page=5)
    
    user_review = None
    if current_user.is_authenticated:
        user_review = db.session.query(Review).filter_by(course_id=course_id, user_id=current_user.id).first()
        
    return render_template('courses/reviews.html', course=course, pagination=pagination, sort_by=sort_by, user_review=user_review)

@bp.route('/<int:course_id>/reviews', methods=['POST'])
@login_required
def create_review(course_id):
    course = course_repository.get_course_by_id(course_id)
    if course is None:
        abort(404)
        
    user_review = db.session.query(Review).filter_by(course_id=course_id, user_id=current_user.id).first()
    if user_review:
        flash('Вы уже оставили отзыв к этому курсу.', 'warning')
        return redirect(url_for('courses.show', course_id=course_id))
        
    rating = request.form.get('rating', type=int)
    text = request.form.get('text', '').strip()
    
    if rating is None or rating < 0 or rating > 5 or not text:
        flash('Пожалуйста, заполните все поля корректно.', 'danger')
        return redirect(url_for('courses.show', course_id=course_id))
        
    review = Review(rating=rating, text=text, course_id=course_id, user_id=current_user.id)
    course.rating_sum += rating
    course.rating_num += 1
    
    db.session.add(review)
    db.session.commit()
    
    flash('Ваш отзыв успешно добавлен!', 'success')
    return redirect(url_for('courses.show', course_id=course_id))
