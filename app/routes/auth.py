from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User
from app.forms import LoginForm, RegistrationForm
from app.utils import log_admin_action

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Неверное имя пользователя или пароль.', 'danger')
            return redirect(url_for('auth.login'))
        if not user.is_active:
            flash('Учётная запись отключена.', 'danger')
            return redirect(url_for('auth.login'))

        login_user(user, remember=form.remember_me.data)
        user.last_login = datetime.utcnow()
        db.session.commit()

        if user.is_admin():
            log_admin_action('Вход в систему', details=f'Администратор {user.username} вошёл')

        next_page = request.args.get('next')
        if not next_page or not next_page.startswith('/'):
            if user.is_admin():
                next_page = url_for('admin.dashboard')
            else:
                next_page = url_for('user.dashboard')
        flash(f'Добро пожаловать, {user.full_name}!', 'success')
        return redirect(next_page)

    return render_template('auth/login.html', form=form, title='Вход')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            full_name=form.full_name.data,
            role='user'
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Регистрация успешна! Теперь вы можете войти.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html', form=form, title='Регистрация')


@auth_bp.route('/logout')
@login_required
def logout():
    if current_user.is_admin():
        log_admin_action('Выход из системы', details=f'Администратор {current_user.username} вышел')
    logout_user()
    flash('Вы вышли из системы.', 'info')
    return redirect(url_for('main.index'))