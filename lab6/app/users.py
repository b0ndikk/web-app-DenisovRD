from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app.models import db, User, Role
from app.utils import validate_user_form
from app.auth import check_rights

bp = Blueprint('users', __name__, url_prefix='/user')

@bp.route('/')
@login_required
@check_rights('view')
def index():
    users = db.session.query(User).all()
    return render_template('users/index.html', users=users)

@bp.route('/<int:user_id>')
@login_required
@check_rights('view')
def show(user_id):
    user = db.session.get(User, user_id)
    if not user:
        flash('Пользователь не найден', 'danger')
        return redirect(url_for('users.index'))
    return render_template('users/show.html', user=user)

@bp.route('/new', methods=['GET', 'POST'])
@login_required
@check_rights('create')
def create():
    roles = db.session.query(Role).all()
    errors = {}
    if request.method == 'POST':
        is_valid, errors = validate_user_form(request.form, is_edit=False)
        if db.session.query(User).filter_by(login=request.form.get('login')).first():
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
                return redirect(url_for('users.index'))
            except Exception as e:
                db.session.rollback()
                flash('Произошла ошибка при сохранении в БД', 'danger')
        else:
            flash('Пожалуйста, исправьте ошибки в форме', 'danger')

    return render_template('users/form.html', roles=roles, errors=errors, user=request.form, is_edit=False)

@bp.route('/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
@check_rights('edit')
def edit(user_id):
    user = db.session.get(User, user_id)
    if not user:
        flash('Пользователь не найден', 'danger')
        return redirect(url_for('users.index'))
        
    roles = db.session.query(Role).all()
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
                return redirect(url_for('users.index'))
            except Exception as e:
                db.session.rollback()
                flash('Произошла ошибка при сохранении в БД', 'danger')
        else:
            flash('Пожалуйста, исправьте ошибки в форме', 'danger')
            return render_template('users/form.html', roles=roles, errors=errors, user=request.form, is_edit=True)
            
    return render_template('users/form.html', roles=roles, errors=errors, user=user, is_edit=True)

@bp.route('/<int:user_id>/delete', methods=['POST'])
@login_required
@check_rights('delete')
def delete(user_id):
    user = db.session.get(User, user_id)
    if user:
        try:
            db.session.delete(user)
            db.session.commit()
            flash('Пользователь успешно удален!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Ошибка при удалении', 'danger')
    return redirect(url_for('users.index'))
