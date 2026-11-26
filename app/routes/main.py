from flask import Blueprint, render_template
from app.models import Client, Excursion, Guide, Booking

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    clients_count = Client.query.count()
    excursions_count = Excursion.query.filter_by(is_active=True).count()
    guides_count = Guide.query.filter_by(is_active=True).count()
    bookings_count = Booking.query.count()

    # Недавние экскурсии для главной
    recent_excursions = (
        Excursion.query
        .filter_by(is_active=True)
        .order_by(Excursion.created_at.desc())
        .limit(6)
        .all()
    )

    return render_template(
        'index.html',
        clients_count=clients_count,
        excursions_count=excursions_count,
        guides_count=guides_count,
        bookings_count=bookings_count,
        recent_excursions=recent_excursions
    )


@main_bp.route('/about')
def about():
    return render_template('about.html')