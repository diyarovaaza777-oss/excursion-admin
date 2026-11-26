from flask import request
from flask_login import current_user
from app import db
from app.models import AdminLog


def log_admin_action(action, entity_type=None, entity_id=None, details=None):
    """Логирование действий администратора"""
    if not current_user.is_authenticated:
        return
    try:
        log = AdminLog(
            user_id=current_user.id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details,
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
    except Exception:
        db.session.rollback()


def admin_required(f):
    """Декоратор: доступ только для администраторов"""
    from functools import wraps
    from flask import flash, redirect, url_for

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Необходимо войти в систему.', 'warning')
            return redirect(url_for('auth.login'))
        if not current_user.is_admin():
            flash('Доступ запрещён. Только для администраторов.', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function