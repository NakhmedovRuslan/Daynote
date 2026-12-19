# Daynote

**Daynote** («Между строк») - веб-приложение для ведения личного дневника. 
Пользователи могут создавать записи, редактировать и удалять их, добавлять к ним фотографии, сохранять понравившиеся записи в избранное.

## Функциональность

### Пользователи
- Регистрация с указанием электронной почты, имени, фамилии и даты рождения.
- Авторизация по электронной почте и паролю.
- Подтверждение электронной почты.
- Просмотр и редактирование профиля.
- Загрузка аватара.
- Смена пароля и восстановление доступа.

### Дневник
- Создание, редактирование и удаление записей.
- Просмотр списка своих записей и подробной информации о каждой записи.
- Поиск по заголовку и содержимому.
- Сортировка и постраничная навигация.
- Разделение записей по категориям.
- Добавление фотографий к записям.
- Добавление записей в избранное.

Каждый пользователь имеет доступ только к собственным записям.

## Технологии

- Python 3.14
- Django 6.1
- PostgreSQL 16
- Redis
- Bootstrap 5.3
- HTML, CSS
- Docker и Docker Compose
- Nginx
- Poetry
- GitHub Actions


## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/NakhmedovRuslan/Daynote.git
cd Daynote
```

### 2. Настройка переменных окружения

Создайте файл `.env` на основе шаблона:

**Windows PowerShell:**
```powershell
Copy-Item .env_temp .env
```

**Linux:**
```bash
cp .env_temp .env
```

Заполните `.env` необходимыми значениями:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

NAME=daynote
USER=postgres
PASSWORD=your-password
HOST=db
PORT=5432

EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=
EMAIL_PORT=465
EMAIL_USE_TLS=False
EMAIL_USE_SSL=True
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
DEFAULT_FROM_EMAIL=

DOCKER_HUB_USERNAME=
IMAGE_TAG=latest
```

Не публикуйте файл `.env` и не добавляйте его в Git.

### 3. Запуск через Docker Compose

Убедитесь, что Docker запущен, затем выполните:

```bash
docker compose up -d --build
```

При запуске контейнера Django автоматически:
- Выполняет миграции базы данных.
- Собирает статические файлы.
- Запускает сервер разработки.

### 4. Создание администратора

```bash
docker compose exec web python manage.py createsuperuser
```

### 5. Доступ к приложению

После запуска приложение доступно по адресу:

- Сайт: http://localhost
- Админ-панель: http://localhost/admin/

## Команды Docker

Остановка контейнеров:

```bash
docker compose down
```

Просмотр запущенных контейнеров:

```bash
docker compose ps
```


Перезапуск приложения после изменений:

```bash
docker compose up -d --build
```

## Автоматический деплой

В проекте настроен GitHub Actions.

При отправке изменений в ветку `dev` автоматически запускается workflow, который:

1. Подключается к серверу по SSH.
2. Получает последние изменения из GitHub.
3. Пересобирает Docker-образы.
4. Обновляет контейнеры приложения.

Для работы автоматического деплоя в GitHub необходимо настроить секреты репозитория:

- `SSH_HOST`
- `SSH_USER`
- `SSH_KEY`
- `SSH_PASSPHRASE`
