# api_yatube

REST API для проекта Yatube — бэкенд на Django REST Framework.

## Стек

- Python 3.13
- Django 5.1
- Django REST Framework 3.15
- Аутентификация по токену (`TokenAuthentication`)
- База данных SQLite

## Установка и запуск

1. Клонируйте репозиторий и перейдите в его директорию.

2. Создайте и активируйте виртуальное окружение:

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux / macOS
   source venv/bin/activate
   ```

3. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Примените миграции:

   ```bash
   cd yatube_api
   python manage.py migrate
   ```

5. Запустите сервер разработки:

   ```bash
   python manage.py runserver
   ```

## Аутентификация

Все эндпоинты API доступны только аутентифицированным пользователям.
Чтобы получить токен, отправьте POST-запрос с логином и паролем:

```
POST /api/v1/api-token-auth/
{
    "username": "<имя пользователя>",
    "password": "<пароль>"
}
```

В ответ придёт токен:

```json
{ "token": "<token>" }
```

Далее передавайте его в заголовке каждого запроса:

```
Authorization: Token <token>
```

## Эндпоинты

| Метод | URL | Описание |
| --- | --- | --- |
| POST | `/api/v1/api-token-auth/` | Получение токена по логину и паролю |
| GET, POST | `/api/v1/posts/` | Список постов / создание поста |
| GET, PUT, PATCH, DELETE | `/api/v1/posts/{post_id}/` | Чтение / изменение / удаление поста |
| GET | `/api/v1/groups/` | Список групп |
| GET | `/api/v1/groups/{group_id}/` | Информация о группе |
| GET, POST | `/api/v1/posts/{post_id}/comments/` | Список комментариев / создание комментария |
| GET, PUT, PATCH, DELETE | `/api/v1/posts/{post_id}/comments/{comment_id}/` | Чтение / изменение / удаление комментария |

Права доступа: авторизованный пользователь может изменять и удалять только
свой контент. При попытке изменить чужой объект возвращается статус
`403 Forbidden`, для неавторизованных запросов — `401 Unauthorized`.
Группы создаются только через админку (`POST /api/v1/groups/` → `405`).

## Тесты

Запуск тестов из корневой директории проекта:

```bash
pytest
```

## Линтер

Проверка стиля кода:

```bash
flake8
```

## Автор

- GitHub: [@Tolpil](https://github.com/Tolpil)
- Репозиторий проекта: [api-yatube](https://github.com/Tolpil/api-yatube)
