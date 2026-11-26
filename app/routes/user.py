from flask import Blueprint, render_template
from flask_login import login_required, current_user

user_bp = Blueprint('user', __name__)


@user_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('user/dashboard.html', title='Личный кабинет')


@user_bp.route('/profile')
@login_required
def profile():
    return render_template('user/profile.html', title='Мой профиль')