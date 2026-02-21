#  GPA Tracker API

Backend-приложение для учета учебных курсов и автоматического расчета GPA.

##  Возможности

- Регистрация и авторизация пользователей (JWT)
- Полный CRUD для курсов (создание, просмотр, обновление, удаление)
- Автоматический расчет GPA
- Изоляция данных — каждый пользователь видит только свои курсы
- Защищённый API

---

## 🛠 Стек технологий

- Python
- Django
- Django REST Framework
- SimpleJWT
- SQLite

---

##  Авторизация

Используется JWT-аутентификация.

### Получение токена:

POST `/api/token/`

```json
{
  "username": "ваш_username",
  "password": "ваш_password"
}
```

Полученный access-токен необходимо передавать в:

Authorization → Bearer Token

---

## Эндпоинты

### Курсы

- GET `/api/courses/` — список курсов пользователя
- POST `/api/courses/` — создать курс
- GET `/api/courses/{id}/` — получить курс
- PUT `/api/courses/{id}/` — обновить курс
- DELETE `/api/courses/{id}/` — удалить курс

---

## Расчет GPA

GPA рассчитывается автоматически на основе:
- оценки
- количества кредитов

В расчет включаются только курсы текущего пользователя.

---

## Запуск проекта

```bash
git clone <repo_url>
cd project
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

