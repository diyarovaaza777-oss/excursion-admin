# Excursion Admin

Система управления экскурсионным бюро. Учебный проект по ПМ.08 «Разработка дизайна веб-приложений».

## Возможности

- Регистрация и авторизация (пароли хешируются)
- Роли: администратор / обычный пользователь
- CRUD: клиенты, экскурсоводы, экскурсии, бронирования
- Поиск и пагинация
- Журнал действий администратора
- CSRF-защита форм
- Страницы ошибок 404 / 500 / 403
- Современный адаптивный интерфейс

## Требования

- Python 3.10+
- MySQL 8.x
- База данных `excursion_admin` (уже должна быть создана)

## Быстрый старт (Windows)

1. Распакуйте архив в папку проекта, например:
   ```
   C:\Users\ВАШЕ_ИМЯ\Documents\Excursion Admin
   ```

2. Откройте папку в VS Code.

3. Активируйте виртуальное окружение (если оно уже есть):
   ```powershell
   .\venv\Scripts\activate
   ```
   Если venv ещё нет:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

4. Установите зависимости (если ещё не установлены):
   ```powershell
   pip install -r requirements.txt
   ```

5. Настройте подключение к MySQL в файле `config.py` (или через переменные окружения):
   - `MYSQL_USER` — обычно `root`
   - `MYSQL_PASSWORD` — ваш пароль MySQL (если пустой — оставьте `''`)
   - `MYSQL_HOST` — `localhost`
   - `MYSQL_DB` — `excursion_admin`

6. Запустите приложение:
   ```powershell
   python run.py
   ```

7. Откройте в браузере: http://127.0.0.1:5000

## Учётные данные по умолчанию

При первом запуске автоматически создаётся администратор:

- **Логин:** `admin`
- **Пароль:** `admin123`

Рекомендуется сменить пароль после первого входа.

## Структура проекта

```
ExcursionAdmin/
├── app/
│   ├── __init__.py          # Создание приложения Flask
│   ├── models.py            # Модели SQLAlchemy
│   ├── forms.py             # WTForms
│   ├── utils.py             # Логирование, декораторы
│   ├── routes/
│   │   ├── main.py
│   │   ├── auth.py
│   │   ├── admin.py
│   │   ├── user.py
│   │   └── errors.py
│   ├── templates/           # Jinja2 шаблоны
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

## GitHub

1. Создайте новый репозиторий на GitHub.
2. В папке проекта:
   ```powershell
   git init
   git add .
   git commit -m "Excursion Admin — учебный проект ПМ.08"
   git branch -M main
   git remote add origin https://github.com/ВАШ_ЛОГИН/excursion-admin.git
   git push -u origin main
   ```

## Автор

Учебный проект для сдачи производственной практики.