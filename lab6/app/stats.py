from flask import Blueprint, render_template, request, Response
from flask_login import current_user, login_required
from app.models import db, VisitLog, User
from app.auth import check_rights
import csv
from io import StringIO
from sqlalchemy import func

stats_bp = Blueprint('stats', __name__, url_prefix='/logs')

@stats_bp.route('/')
@login_required
@check_rights('view_logs')
def index():
    page = request.args.get('page', 1, type=int)
    
    query = db.session.query(VisitLog)
    if current_user.role and current_user.role.name == 'Пользователь':
        query = query.filter(VisitLog.user_id == current_user.id)
        
    logs = query.order_by(VisitLog.created_at.desc()).paginate(page=page, per_page=10)
    return render_template('stats/logs.html', logs=logs)

@stats_bp.route('/pages')
@login_required
@check_rights('view_logs')
def pages():
    query = db.session.query(VisitLog.path, func.count(VisitLog.id).label('count'))
    if current_user.role and current_user.role.name == 'Пользователь':
        query = query.filter(VisitLog.user_id == current_user.id)
        
    stats = query.group_by(VisitLog.path).order_by(func.count(VisitLog.id).desc()).all()
    return render_template('stats/pages.html', stats=stats)

@stats_bp.route('/pages/csv')
@login_required
@check_rights('view_logs')
def pages_csv():
    query = db.session.query(VisitLog.path, func.count(VisitLog.id).label('count'))
    if current_user.role and current_user.role.name == 'Пользователь':
        query = query.filter(VisitLog.user_id == current_user.id)
        
    stats = query.group_by(VisitLog.path).order_by(func.count(VisitLog.id).desc()).all()
    
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['№', 'Страница', 'Количество посещений'])
    for idx, stat in enumerate(stats, 1):
        cw.writerow([idx, stat.path, stat.count])
        
    return Response(
        si.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=pages_stats.csv"}
    )

@stats_bp.route('/users')
@login_required
@check_rights('view_logs')
def users():
    # Only Admin can see stats for all users? Or user can see stats for themselves?
    # Requirement: "В таблице будут колонки №, Пользователь, Количество посещений"
    # User will only see one row (themself) if we filter. 
    # That's fine, let's keep consistency.
    query = db.session.query(VisitLog.user_id, func.count(VisitLog.id).label('count'))
    if current_user.role and current_user.role.name == 'Пользователь':
        query = query.filter(VisitLog.user_id == current_user.id)
        
    stats_query = query.group_by(VisitLog.user_id).order_by(func.count(VisitLog.id).desc()).all()
    
    # We need to map user_id to User name
    stats = []
    for user_id, count in stats_query:
        if user_id:
            user = db.session.get(User, user_id)
            name = f"{user.last_name or ''} {user.first_name} {user.middle_name or ''}".strip()
        else:
            name = "Неаутентифицированный пользователь"
        stats.append({'name': name, 'count': count})
        
    return render_template('stats/users.html', stats=stats)

@stats_bp.route('/users/csv')
@login_required
@check_rights('view_logs')
def users_csv():
    query = db.session.query(VisitLog.user_id, func.count(VisitLog.id).label('count'))
    if current_user.role and current_user.role.name == 'Пользователь':
        query = query.filter(VisitLog.user_id == current_user.id)
        
    stats_query = query.group_by(VisitLog.user_id).order_by(func.count(VisitLog.id).desc()).all()
    
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['№', 'Пользователь', 'Количество посещений'])
    for idx, (user_id, count) in enumerate(stats_query, 1):
        if user_id:
            user = db.session.get(User, user_id)
            name = f"{user.last_name or ''} {user.first_name} {user.middle_name or ''}".strip()
        else:
            name = "Неаутентифицированный пользователь"
        cw.writerow([idx, name, count])
        
    return Response(
        si.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=users_stats.csv"}
    )
