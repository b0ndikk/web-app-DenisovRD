from functools import wraps
from flask import flash, redirect, url_for, current_app
from flask_login import current_user

def check_rights(action):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash("У вас недостаточно прав для доступа к данной странице.", "danger")
                return redirect(url_for('index'))
                
            role = current_user.role.name if current_user.role else ''
            user_id = kwargs.get('user_id')
            
            if role == 'Администратор':
                return f(*args, **kwargs)
                
            if role == 'Пользователь':
                if action == 'view':
                    return f(*args, **kwargs) # Users can view their own profile, wait, the prompt: "просмотр своего профиля"
                    # But the requirement in Lab4 was: "Просмотр записи... Доступ к этой странице имеют все пользователи."
                    # Wait, Lab 5 says: "У пользователей с ролью "Пользователь" есть право на: ... просмотр своего профиля".
                    # So if role == User, they can ONLY view their own profile? Or they can view any?
                    # The prompt explicitly says: "У пользователей с ролью 'Администратор' есть право на: просмотр профиля пользователя... У пользователей с ролью 'Пользователь' есть право на: просмотр своего профиля"
                    # It changes the rule! Normal users can only view their own profile now.
                    # Wait, if `user_id` is not provided (e.g. they view the index), it doesn't need this check. The view profile route has `user_id`.
                if action == 'view' and user_id == current_user.id:
                    return f(*args, **kwargs)
                if action == 'edit' and user_id == current_user.id:
                    return f(*args, **kwargs)
                if action == 'view_logs':
                    # Can access logs, filtering happens in view
                    return f(*args, **kwargs)
                    
            flash("У вас недостаточно прав для доступа к данной странице.", "danger")
            return redirect(url_for('index'))
        return decorated_function
    return decorator
