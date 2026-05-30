from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Role, VisitLog
from utils import validate_user_form, validate_password
from auth import check_rights
from stats import stats_bp
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'lab4_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lab4.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Необходимо пройти процедуру аутентификации.'
login_manager.login_message_category = 'warning'

app.register_blueprint(stats_bp)

@app.before_request
def log_visit():
    if request.path.startswith('/static/'):
        return
    user_id = current_user.id if current_user.is_authenticated else None
    visit = VisitLog(path=request.path, user_id=user_id)
    db.session.add(visit)
    try:
        db.session.commit()
    except:
        db.session.rollback()

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Initialize DB
with app.app_context():
    db.create_all()
    if not Role.query.first():
        db.session.add(Role(name='Администратор', description='Полный доступ'))
        db.session.add(Role(name='Пользователь', description='Обычный пользователь'))
        db.session.commit()
    if not User.query.filter_by(login='admin').first():
        admin = User(login='admin', last_name='Иванов', first_name='Иван', role_id=1)
        admin.set_password('Admin123!')
        db.session.add(admin)
        db.session.commit()

@app.route('/')
def index():
    users = User.query.all()
    return render_template('index.html', users=users)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        login = request.form.get('login')
        password = request.form.get('password')
        remember = bool(request.form.get('remember'))
        user = User.query.filter_by(login=login).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash('Успешный вход', 'success')
            next_page = request.args.get('next')
            return redirect(next_page if next_page else url_for('index'))
        flash('Неверные логин или пароль', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('index'))

@app.route('/user/<int:user_id>')
@login_required
@check_rights('view')
def show_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        flash('Пользователь не найден', 'danger')
        return redirect(url_for('index'))
    return render_template('show.html', user=user)

@app.route('/user/new', methods=['GET', 'POST'])
@login_required
@check_rights('create')
def create_user():
    roles = Role.query.all()
    errors = {}
    if request.method == 'POST':
        is_valid, errors = validate_user_form(request.form, is_edit=False)
        if User.query.filter_by(login=request.form.get('login')).first():
            errors['login'] = "Такой логин уже существует"
            is_valid = False

        if is_valid:
            try:
                user = User(
                    login=request.form.get('login'),
                    last_name=request.form.get('last_name'),
                    first_name=request.form.get('first_name'),
                    middle_name=request.form.get('middle_name'),
                    role_id=request.form.get('role_id') or None
                )
                user.set_password(request.form.get('password'))
                db.session.add(user)
                db.session.commit()
                flash('Пользователь успешно создан!', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                db.session.rollback()
                flash('Произошла ошибка при сохранении в БД', 'danger')
        else:
            flash('Пожалуйста, исправьте ошибки в форме', 'danger')

    return render_template('form.html', roles=roles, errors=errors, user=request.form, is_edit=False)

@app.route('/user/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
@check_rights('edit')
def edit_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        flash('Пользователь не найден', 'danger')
        return redirect(url_for('index'))
        
    roles = Role.query.all()
    errors = {}
    
    if request.method == 'POST':
        is_valid, errors = validate_user_form(request.form, is_edit=True)
        if is_valid:
            try:
                user.last_name = request.form.get('last_name')
                user.first_name = request.form.get('first_name')
                user.middle_name = request.form.get('middle_name')
                if current_user.role and current_user.role.name == 'Администратор':
                    user.role_id = request.form.get('role_id') or None
                db.session.commit()
                flash('Данные пользователя успешно обновлены!', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                db.session.rollback()
                flash('Произошла ошибка при сохранении в БД', 'danger')
        else:
            flash('Пожалуйста, исправьте ошибки в форме', 'danger')
            return render_template('form.html', roles=roles, errors=errors, user=request.form, is_edit=True)
            
    # GET request
    return render_template('form.html', roles=roles, errors=errors, user=user, is_edit=True)

@app.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
@check_rights('delete')
def delete_user(user_id):
    user = db.session.get(User, user_id)
    if user:
        try:
            db.session.delete(user)
            db.session.commit()
            flash('Пользователь успешно удален!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Ошибка при удалении', 'danger')
    return redirect(url_for('index'))

@app.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    errors = {}
    if request.method == 'POST':
        old_password = request.form.get('old_password')
        new_password = request.form.get('new_password')
        repeat_password = request.form.get('repeat_password')
        
        if not current_user.check_password(old_password):
            errors['old_password'] = "Неверный старый пароль"
            
        if new_password != repeat_password:
            errors['repeat_password'] = "Пароли не совпадают"
            
        is_valid, pass_msg = validate_password(new_password)
        if not is_valid:
            errors['new_password'] = pass_msg
            
        if not errors:
            current_user.set_password(new_password)
            db.session.commit()
            flash('Пароль успешно изменён', 'success')
            return redirect(url_for('index'))
            
        flash('Пожалуйста, исправьте ошибки', 'danger')
        
    return render_template('change_password.html', errors=errors)

if __name__ == '__main__':
    app.run(debug=True)
