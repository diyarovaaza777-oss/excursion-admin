from datetime import datetime
from decimal import Decimal
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import or_
from app import db
from app.models import User, Client, Guide, Excursion, Booking, AdminLog
from app.forms import ClientForm, GuideForm, ExcursionForm, BookingForm
from app.utils import admin_required, log_admin_action

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    stats = {
        'clients': Client.query.count(),
        'guides': Guide.query.count(),
        'excursions': Excursion.query.count(),
        'bookings': Booking.query.count(),
        'users': User.query.count(),
        'pending_bookings': Booking.query.filter_by(status='pending').count(),
    }
    recent_logs = AdminLog.query.order_by(AdminLog.created_at.desc()).limit(10).all()
    recent_bookings = Booking.query.order_by(Booking.created_at.desc()).limit(5).all()
    return render_template(
        'admin/dashboard.html',
        title='Панель администратора',
        stats=stats,
        recent_logs=recent_logs,
        recent_bookings=recent_bookings
    )


# ==================== КЛИЕНТЫ ====================

@admin_bp.route('/clients')
@login_required
@admin_required
def clients_list():
    page = request.args.get('page', 1, type=int)
    q = request.args.get('q', '', type=str).strip()
    query = Client.query
    if q:
        query = query.filter(or_(
            Client.full_name.ilike(f'%{q}%'),
            Client.phone.ilike(f'%{q}%'),
            Client.email.ilike(f'%{q}%')
        ))
    pagination = query.order_by(Client.created_at.desc()).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/clients/list.html',
        title='Клиенты',
        clients=pagination.items,
        pagination=pagination,
        q=q
    )


@admin_bp.route('/clients/add', methods=['GET', 'POST'])
@login_required
@admin_required
def client_add():
    form = ClientForm()
    if form.validate_on_submit():
        client = Client(
            full_name=form.full_name.data,
            phone=form.phone.data,
            email=form.email.data or None,
            passport=form.passport.data or None,
            notes=form.notes.data or None
        )
        db.session.add(client)
        db.session.commit()
        log_admin_action('Создание клиента', 'Client', client.id, f'Клиент: {client.full_name}')
        flash('Клиент успешно добавлен.', 'success')
        return redirect(url_for('admin.clients_list'))
    return render_template('admin/clients/form.html', title='Добавить клиента', form=form)


@admin_bp.route('/clients/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def client_edit(id):
    client = Client.query.get_or_404(id)
    form = ClientForm(obj=client)
    if form.validate_on_submit():
        client.full_name = form.full_name.data
        client.phone = form.phone.data
        client.email = form.email.data or None
        client.passport = form.passport.data or None
        client.notes = form.notes.data or None
        db.session.commit()
        log_admin_action('Редактирование клиента', 'Client', client.id, f'Клиент: {client.full_name}')
        flash('Данные клиента обновлены.', 'success')
        return redirect(url_for('admin.clients_list'))
    return render_template('admin/clients/form.html', title='Редактировать клиента', form=form, client=client)


@admin_bp.route('/clients/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def client_delete(id):
    client = Client.query.get_or_404(id)
    name = client.full_name
    db.session.delete(client)
    db.session.commit()
    log_admin_action('Удаление клиента', 'Client', id, f'Клиент: {name}')
    flash(f'Клиент «{name}» удалён.', 'success')
    return redirect(url_for('admin.clients_list'))


# ==================== ЭКСКУРСОВОДЫ ====================

@admin_bp.route('/guides')
@login_required
@admin_required
def guides_list():
    page = request.args.get('page', 1, type=int)
    q = request.args.get('q', '', type=str).strip()
    query = Guide.query
    if q:
        query = query.filter(or_(
            Guide.full_name.ilike(f'%{q}%'),
            Guide.phone.ilike(f'%{q}%'),
            Guide.specialization.ilike(f'%{q}%')
        ))
    pagination = query.order_by(Guide.full_name).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/guides/list.html',
        title='Экскурсоводы',
        guides=pagination.items,
        pagination=pagination,
        q=q
    )


@admin_bp.route('/guides/add', methods=['GET', 'POST'])
@login_required
@admin_required
def guide_add():
    form = GuideForm()
    if form.validate_on_submit():
        guide = Guide(
            full_name=form.full_name.data,
            phone=form.phone.data,
            email=form.email.data or None,
            specialization=form.specialization.data or None,
            experience_years=form.experience_years.data or 0,
            is_active=form.is_active.data,
            notes=form.notes.data or None
        )
        db.session.add(guide)
        db.session.commit()
        log_admin_action('Создание экскурсовода', 'Guide', guide.id, f'Экскурсовод: {guide.full_name}')
        flash('Экскурсовод успешно добавлен.', 'success')
        return redirect(url_for('admin.guides_list'))
    return render_template('admin/guides/form.html', title='Добавить экскурсовода', form=form)


@admin_bp.route('/guides/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def guide_edit(id):
    guide = Guide.query.get_or_404(id)
    form = GuideForm(obj=guide)
    if form.validate_on_submit():
        guide.full_name = form.full_name.data
        guide.phone = form.phone.data
        guide.email = form.email.data or None
        guide.specialization = form.specialization.data or None
        guide.experience_years = form.experience_years.data or 0
        guide.is_active = form.is_active.data
        guide.notes = form.notes.data or None
        db.session.commit()
        log_admin_action('Редактирование экскурсовода', 'Guide', guide.id, f'Экскурсовод: {guide.full_name}')
        flash('Данные экскурсовода обновлены.', 'success')
        return redirect(url_for('admin.guides_list'))
    return render_template('admin/guides/form.html', title='Редактировать экскурсовода', form=form, guide=guide)


@admin_bp.route('/guides/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def guide_delete(id):
    guide = Guide.query.get_or_404(id)
    name = guide.full_name
    # Проверяем, есть ли связанные экскурсии
    if guide.excursions.count() > 0:
        flash('Нельзя удалить экскурсовода, у которого есть экскурсии. Сначала отвяжите их.', 'warning')
        return redirect(url_for('admin.guides_list'))
    db.session.delete(guide)
    db.session.commit()
    log_admin_action('Удаление экскурсовода', 'Guide', id, f'Экскурсовод: {name}')
    flash(f'Экскурсовод «{name}» удалён.', 'success')
    return redirect(url_for('admin.guides_list'))


# ==================== ЭКСКУРСИИ ====================

@admin_bp.route('/excursions')
@login_required
@admin_required
def excursions_list():
    page = request.args.get('page', 1, type=int)
    q = request.args.get('q', '', type=str).strip()
    query = Excursion.query
    if q:
        query = query.filter(or_(
            Excursion.title.ilike(f'%{q}%'),
            Excursion.location.ilike(f'%{q}%')
        ))
    pagination = query.order_by(Excursion.created_at.desc()).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/excursions/list.html',
        title='Экскурсии',
        excursions=pagination.items,
        pagination=pagination,
        q=q
    )


@admin_bp.route('/excursions/add', methods=['GET', 'POST'])
@login_required
@admin_required
def excursion_add():
    form = ExcursionForm()
    form.guide_id.choices = [(0, '— Не выбран —')] + [
        (g.id, g.full_name) for g in Guide.query.filter_by(is_active=True).order_by(Guide.full_name).all()
    ]
    if form.validate_on_submit():
        guide_id = form.guide_id.data if form.guide_id.data and form.guide_id.data != 0 else None
        excursion = Excursion(
            title=form.title.data,
            description=form.description.data or None,
            location=form.location.data,
            duration_hours=form.duration_hours.data,
            price=form.price.data,
            max_participants=form.max_participants.data,
            guide_id=guide_id,
            is_active=form.is_active.data
        )
        db.session.add(excursion)
        db.session.commit()
        log_admin_action('Создание экскурсии', 'Excursion', excursion.id, f'Экскурсия: {excursion.title}')
        flash('Экскурсия успешно добавлена.', 'success')
        return redirect(url_for('admin.excursions_list'))
    return render_template('admin/excursions/form.html', title='Добавить экскурсию', form=form)


@admin_bp.route('/excursions/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def excursion_edit(id):
    excursion = Excursion.query.get_or_404(id)
    form = ExcursionForm(obj=excursion)
    form.guide_id.choices = [(0, '— Не выбран —')] + [
        (g.id, g.full_name) for g in Guide.query.filter_by(is_active=True).order_by(Guide.full_name).all()
    ]
    if form.validate_on_submit():
        excursion.title = form.title.data
        excursion.description = form.description.data or None
        excursion.location = form.location.data
        excursion.duration_hours = form.duration_hours.data
        excursion.price = form.price.data
        excursion.max_participants = form.max_participants.data
        excursion.guide_id = form.guide_id.data if form.guide_id.data and form.guide_id.data != 0 else None
        excursion.is_active = form.is_active.data
        db.session.commit()
        log_admin_action('Редактирование экскурсии', 'Excursion', excursion.id, f'Экскурсия: {excursion.title}')
        flash('Данные экскурсии обновлены.', 'success')
        return redirect(url_for('admin.excursions_list'))
    if excursion.guide_id:
        form.guide_id.data = excursion.guide_id
    else:
        form.guide_id.data = 0
    return render_template('admin/excursions/form.html', title='Редактировать экскурсию', form=form, excursion=excursion)


@admin_bp.route('/excursions/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def excursion_delete(id):
    excursion = Excursion.query.get_or_404(id)
    title = excursion.title
    db.session.delete(excursion)
    db.session.commit()
    log_admin_action('Удаление экскурсии', 'Excursion', id, f'Экскурсия: {title}')
    flash(f'Экскурсия «{title}» удалена.', 'success')
    return redirect(url_for('admin.excursions_list'))


# ==================== БРОНИРОВАНИЯ ====================

@admin_bp.route('/bookings')
@login_required
@admin_required
def bookings_list():
    page = request.args.get('page', 1, type=int)
    q = request.args.get('q', '', type=str).strip()
    status = request.args.get('status', '', type=str)
    query = Booking.query
    if q:
        query = query.join(Client).join(Excursion).filter(or_(
            Client.full_name.ilike(f'%{q}%'),
            Excursion.title.ilike(f'%{q}%')
        ))
    if status:
        query = query.filter(Booking.status == status)
    pagination = query.order_by(Booking.created_at.desc()).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/bookings/list.html',
        title='Бронирования',
        bookings=pagination.items,
        pagination=pagination,
        q=q,
        status=status
    )


@admin_bp.route('/bookings/add', methods=['GET', 'POST'])
@login_required
@admin_required
def booking_add():
    form = BookingForm()
    form.client_id.choices = [(c.id, c.full_name) for c in Client.query.order_by(Client.full_name).all()]
    form.excursion_id.choices = [
        (e.id, f'{e.title} — {e.price} ₽') for e in Excursion.query.filter_by(is_active=True).order_by(Excursion.title).all()
    ]
    if form.validate_on_submit():
        excursion = Excursion.query.get(form.excursion_id.data)
        total = Decimal(str(excursion.price)) * form.participants.data
        booking = Booking(
            client_id=form.client_id.data,
            excursion_id=form.excursion_id.data,
            booking_date=form.booking_date.data,
            participants=form.participants.data,
            total_price=total,
            status=form.status.data,
            notes=form.notes.data or None
        )
        db.session.add(booking)
        db.session.commit()
        log_admin_action('Создание бронирования', 'Booking', booking.id, f'Бронь #{booking.id}')
        flash('Бронирование успешно создано.', 'success')
        return redirect(url_for('admin.bookings_list'))
    return render_template('admin/bookings/form.html', title='Новое бронирование', form=form)


@admin_bp.route('/bookings/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def booking_edit(id):
    booking = Booking.query.get_or_404(id)
    form = BookingForm(obj=booking)
    form.client_id.choices = [(c.id, c.full_name) for c in Client.query.order_by(Client.full_name).all()]
    form.excursion_id.choices = [
        (e.id, f'{e.title} — {e.price} ₽') for e in Excursion.query.order_by(Excursion.title).all()
    ]
    if form.validate_on_submit():
        excursion = Excursion.query.get(form.excursion_id.data)
        booking.client_id = form.client_id.data
        booking.excursion_id = form.excursion_id.data
        booking.booking_date = form.booking_date.data
        booking.participants = form.participants.data
        booking.total_price = Decimal(str(excursion.price)) * form.participants.data
        booking.status = form.status.data
        booking.notes = form.notes.data or None
        db.session.commit()
        log_admin_action('Редактирование бронирования', 'Booking', booking.id, f'Бронь #{booking.id}')
        flash('Бронирование обновлено.', 'success')
        return redirect(url_for('admin.bookings_list'))
    return render_template('admin/bookings/form.html', title='Редактировать бронирование', form=form, booking=booking)


@admin_bp.route('/bookings/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def booking_delete(id):
    booking = Booking.query.get_or_404(id)
    db.session.delete(booking)
    db.session.commit()
    log_admin_action('Удаление бронирования', 'Booking', id, f'Бронь #{id}')
    flash('Бронирование удалено.', 'success')
    return redirect(url_for('admin.bookings_list'))


# ==================== ПОЛЬЗОВАТЕЛИ ====================

@admin_bp.route('/users')
@login_required
@admin_required
def users_list():
    page = request.args.get('page', 1, type=int)
    q = request.args.get('q', '', type=str).strip()
    query = User.query
    if q:
        query = query.filter(or_(
            User.username.ilike(f'%{q}%'),
            User.email.ilike(f'%{q}%'),
            User.full_name.ilike(f'%{q}%')
        ))
    pagination = query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/users/list.html',
        title='Пользователи',
        users=pagination.items,
        pagination=pagination,
        q=q
    )


@admin_bp.route('/users/<int:id>/toggle', methods=['POST'])
@login_required
@admin_required
def user_toggle(id):
    user = User.query.get_or_404(id)
    if user.id == current_user.id:
        flash('Нельзя изменить статус своего аккаунта.', 'warning')
        return redirect(url_for('admin.users_list'))
    user.is_active = not user.is_active
    db.session.commit()
    status = 'активирован' if user.is_active else 'деактивирован'
    log_admin_action(f'Пользователь {status}', 'User', user.id, f'Пользователь: {user.username}')
    flash(f'Пользователь {user.username} {status}.', 'success')
    return redirect(url_for('admin.users_list'))


# ==================== ЛОГИ ====================

@admin_bp.route('/logs')
@login_required
@admin_required
def logs_list():
    page = request.args.get('page', 1, type=int)
    pagination = AdminLog.query.order_by(AdminLog.created_at.desc()).paginate(
        page=page, per_page=current_app.config['ITEMS_PER_PAGE'], error_out=False
    )
    return render_template(
        'admin/logs.html',
        title='Журнал действий',
        logs=pagination.items,
        pagination=pagination
    )