from flask_wtf import FlaskForm
from wtforms import (
    StringField, PasswordField, SubmitField, TextAreaField,
    SelectField, IntegerField, FloatField, DateField, BooleanField, DecimalField
)
from wtforms.validators import (
    DataRequired, Email, EqualTo, Length, Optional,
    NumberRange, ValidationError
)
from app.models import User


class LoginForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[
        DataRequired(message='Введите имя пользователя'),
        Length(min=3, max=64)
    ])
    password = PasswordField('Пароль', validators=[
        DataRequired(message='Введите пароль')
    ])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')


class RegistrationForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[
        DataRequired(message='Введите имя пользователя'),
        Length(min=3, max=64, message='От 3 до 64 символов')
    ])
    email = StringField('Email', validators=[
        DataRequired(message='Введите email'),
        Email(message='Некорректный email')
    ])
    full_name = StringField('ФИО', validators=[
        DataRequired(message='Введите ФИО'),
        Length(min=2, max=120)
    ])
    password = PasswordField('Пароль', validators=[
        DataRequired(message='Введите пароль'),
        Length(min=6, message='Минимум 6 символов')
    ])
    password2 = PasswordField('Повторите пароль', validators=[
        DataRequired(message='Повторите пароль'),
        EqualTo('password', message='Пароли не совпадают')
    ])
    submit = SubmitField('Зарегистрироваться')

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Это имя пользователя уже занято')

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Этот email уже зарегистрирован')


class ClientForm(FlaskForm):
    full_name = StringField('ФИО', validators=[
        DataRequired(message='Введите ФИО'),
        Length(min=2, max=120)
    ])
    phone = StringField('Телефон', validators=[
        DataRequired(message='Введите телефон'),
        Length(min=5, max=20)
    ])
    email = StringField('Email', validators=[
        Optional(),
        Email(message='Некорректный email')
    ])
    passport = StringField('Паспорт', validators=[
        Optional(),
        Length(max=20)
    ])
    notes = TextAreaField('Заметки', validators=[Optional()])
    submit = SubmitField('Сохранить')


class GuideForm(FlaskForm):
    full_name = StringField('ФИО', validators=[
        DataRequired(message='Введите ФИО'),
        Length(min=2, max=120)
    ])
    phone = StringField('Телефон', validators=[
        DataRequired(message='Введите телефон'),
        Length(min=5, max=20)
    ])
    email = StringField('Email', validators=[
        Optional(),
        Email(message='Некорректный email')
    ])
    specialization = StringField('Специализация', validators=[
        Optional(),
        Length(max=100)
    ])
    experience_years = IntegerField('Опыт (лет)', validators=[
        Optional(),
        NumberRange(min=0, max=60)
    ], default=0)
    is_active = BooleanField('Активен', default=True)
    notes = TextAreaField('Заметки', validators=[Optional()])
    submit = SubmitField('Сохранить')


class ExcursionForm(FlaskForm):
    title = StringField('Название', validators=[
        DataRequired(message='Введите название'),
        Length(min=3, max=200)
    ])
    description = TextAreaField('Описание', validators=[Optional()])
    location = StringField('Место проведения', validators=[
        DataRequired(message='Введите место'),
        Length(max=150)
    ])
    duration_hours = FloatField('Длительность (часов)', validators=[
        DataRequired(message='Укажите длительность'),
        NumberRange(min=0.5, max=24)
    ], default=2.0)
    price = DecimalField('Цена (руб.)', validators=[
        DataRequired(message='Укажите цену'),
        NumberRange(min=0)
    ], places=2)
    max_participants = IntegerField('Макс. участников', validators=[
        DataRequired(),
        NumberRange(min=1, max=200)
    ], default=20)
    guide_id = SelectField('Экскурсовод', coerce=int, validators=[Optional()])
    is_active = BooleanField('Активна', default=True)
    submit = SubmitField('Сохранить')


class BookingForm(FlaskForm):
    client_id = SelectField('Клиент', coerce=int, validators=[
        DataRequired(message='Выберите клиента')
    ])
    excursion_id = SelectField('Экскурсия', coerce=int, validators=[
        DataRequired(message='Выберите экскурсию')
    ])
    booking_date = DateField('Дата экскурсии', validators=[
        DataRequired(message='Укажите дату')
    ], format='%Y-%m-%d')
    participants = IntegerField('Количество участников', validators=[
        DataRequired(),
        NumberRange(min=1, max=100)
    ], default=1)
    status = SelectField('Статус', choices=[
        ('pending', 'Ожидает'),
        ('confirmed', 'Подтверждено'),
        ('cancelled', 'Отменено'),
        ('completed', 'Завершено')
    ], default='pending')
    notes = TextAreaField('Заметки', validators=[Optional()])
    submit = SubmitField('Сохранить')


class SearchForm(FlaskForm):
    q = StringField('Поиск', validators=[Optional()])
    submit = SubmitField('Найти')