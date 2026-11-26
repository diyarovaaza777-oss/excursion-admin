from app import create_app, db
from app.models import User, Client, Guide, Excursion, Booking, AdminLog

app = create_app()


@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'Client': Client,
        'Guide': Guide,
        'Excursion': Excursion,
        'Booking': Booking,
        'AdminLog': AdminLog,
    }


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Создаём администратора по умолчанию, если его нет
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@excursion.local',
                full_name='Администратор системы',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print('Создан администратор: admin / admin123')
        else:
            print('Администратор уже существует')
    app.run(debug=True, host='127.0.0.1', port=5000)