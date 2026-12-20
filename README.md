# Flaskr (based on the Flask tutorial)

> Учебный блог на Flask, основанный на официальном туториале Flask: регистрация и вход, посты, лайки, теги, поиск, сортировка и профили пользователей.
>
> Educational Flask blog based on the official Flask tutorial, extended for practice with likes, tags, search, sorting and user profiles.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=flat-square&logo=jinja&logoColor=white)](https://jinja.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

## About / О проекте

Flaskr — учебный блог, который начинался как пример из официального туториала Flask и затем дорабатывался для практики. Базовые возможности — регистрация, вход, выход, публикация постов и хранение данных в SQLite — взяты из туториала. Лайки, теги, поиск, сортировка, профили пользователей и часть валидации добавлены сверх него.

The project started from the official Flask tutorial example and was extended for practice. Authentication, posts and the SQLite setup come from the tutorial; likes, tags, search, sorting, user profiles and additional validation were added on top.

- Официальный туториал: [Flask Tutorial](https://flask.palletsprojects.com/en/stable/tutorial/)
- Исходный пример туториала: [`flaskr`](https://github.com/pallets/flask/tree/main/examples/tutorial/flaskr)

## Features added beyond the tutorial / Что добавлено сверх туториала

- **Лайки постов** — пользователь может лайкнуть пост, повторный лайк того же поста игнорируется; количество лайков отображается в списке.
- **Теги** — таблицы `tags` и `post_tags`, стартовый набор тегов, выбор тегов при создании и редактировании поста, вывод тегов у поста.
- **Поиск и сортировка** — поиск по заголовку (`q`) и переключение порядка по дате (`sort=asc|desc`).
- **Счётчик постов** — на главной странице показывается количество найденных постов.
- **Профили пользователей** — страница `/user/<username>` со списком постов пользователя.
- **Удаление постов** — автор может удалить пост с подтверждением; вместе с постом удаляются его лайки и связи с тегами.
- **Валидация и сообщения об ошибках** — проверка пустых полей, flash-сообщения и отдельные стили для ошибок.

## Tech stack / Стек

- Python 3.10+
- Flask 3.1, Jinja2
- SQLite (`sqlite3` из стандартной библиотеки)
- Werkzeug password hashing
- HTML/CSS

## Project structure / Структура

```text
.
├── flaskr/
│   ├── __init__.py        # create_app(), регистрация blueprints
│   ├── auth.py            # регистрация, вход, выход
│   ├── blog.py            # посты, лайки, теги, поиск, сортировка, профили
│   ├── db.py              # подключение к SQLite и команда init-db
│   ├── schema.sql         # схема таблиц и стартовые теги
│   ├── static/style.css
│   └── templates/         # Jinja2-шаблоны
├── requirements.txt
├── LICENSE
└── README.md
```

## Quick start / Быстрый старт

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Установка зависимостей, создание базы и запуск:

```bash
pip install -r requirements.txt
flask --app flaskr init-db
flask --app flaskr run --debug
```

Откройте <http://127.0.0.1:5000>. Команда `init-db` пересоздаёт таблицы в `instance/flaskr.sqlite` и заполняет справочник тегов, поэтому не запускайте её поверх базы, данные которой нужно сохранить.

## Routes / Маршруты

| Метод | Маршрут | Назначение |
| --- | --- | --- |
| `GET`, `POST` | `/auth/register` | Регистрация пользователя |
| `GET`, `POST` | `/auth/login` | Вход |
| `GET` | `/auth/logout` | Выход |
| `GET` | `/` | Список постов, поиск `q` и сортировка `sort` |
| `GET`, `POST` | `/create` | Создание поста с выбором тегов (нужен вход) |
| `GET`, `POST` | `/<id>/update` | Редактирование своего поста и его тегов |
| `POST` | `/<id>/delete` | Удаление своего поста |
| `POST` | `/like/<id>` | Поставить лайк посту |
| `GET` | `/user/<username>` | Профиль пользователя и его посты |

## Known limitations / Ограничения

- проект учебный и не предназначен для production;
- автоматических тестов нет;
- `SECRET_KEY` и режим `debug` рассчитаны на локальный запуск;
- нет CSRF-защиты и управления справочником тегов из интерфейса;
- используется SQLite и встроенный сервер Flask.

## License / Лицензия

[MIT](LICENSE) © 2026 jcode (isqra).

Код основан на примере `flaskr` из официального туториала Flask (проект Flask распространяется под BSD-3-Clause); оригинальные идеи и базовая структура принадлежат автору туториала.
