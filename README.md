# TodoApp – Django Task Management Application

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2-green.svg)
![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)
![Redis](https://img.shields.io/badge/Redis-Cache-red.svg)
![Celery](https://img.shields.io/badge/Celery-Background%20Tasks-green.svg)

TodoApp is a task management application built with Django. It provides a user-friendly interface for managing daily tasks, allowing users to create, update, complete, and delete their tasks.

The project also provides REST API endpoints and integrates several technologies, including PostgreSQL, Redis, Celery, and Nginx. The entire application is containerized using Docker Compose for easier deployment and management.

---

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation and Deployment](#installation-and-deployment)
- [Database Initialization](#database-initialization)
- [Accessing the Application](#accessing-the-application)
- [API Documentation](#api-documentation)
- [Redis Caching](#redis-caching)
- [Celery Background Tasks](#celery-background-tasks)
- [Performance Testing](#performance-testing)
- [Code Quality](#code-quality)
- [Useful Docker Commands](#useful-docker-commands)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)
- [Future Improvements](#future-improvements)

---

## Features

- **Task Management:** Create, update, complete, and delete personal tasks.
- **User Authentication:** Custom user model based on Django `AbstractBaseUser`.
- **User Profiles:** Profile management associated with registered users.
- **Email Verification:** Email verification using SMTP4Dev.
- **REST API:** API endpoints for interacting with application resources.
- **API Documentation:** Interactive API documentation using Swagger and Redoc.
- **Background Tasks:** Asynchronous task processing using Celery and Redis.
- **Caching:** Redis-based caching to improve application performance.
- **Cache Invalidation:** Automatically invalidate user-specific task caches when tasks are created, updated, or deleted.
- **Database:** PostgreSQL for persistent data storage.
- **Reverse Proxy:** Nginx for handling incoming HTTP requests.
- **Containerization:** Docker and Docker Compose for deployment.
- **Testing:** Automated tests using Pytest.
- **Random Data Generation:** Faker for generating sample data.
- **Performance Testing:** Locust for generating artificial traffic and testing API performance.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Django 4.2 | Web framework |
| Django REST Framework | REST API development |
| PostgreSQL | Relational database |
| Redis | Caching and message broker |
| Celery | Background task processing |
| django-redis | Django Redis cache backend |
| Gunicorn | WSGI application server |
| Nginx | Web server and reverse proxy |
| Docker | Containerization |
| Docker Compose | Container orchestration |
| Pytest | Automated testing |
| Locust | Performance testing |
| Bootstrap 5 | Frontend styling |
| Black | Python code formatting |
| Flake8 | Python code linting |

---

## Architecture

The application uses a multi-container architecture managed by Docker Compose.

### Main Services

| Service | Description |
|---|---|
| `nginx` | Receives HTTP requests and forwards them to the backend |
| `backend_todoapp` | Runs the Django application using Gunicorn |
| `postgresql` | Stores application data |
| `redis_todoapp` | Provides caching and message broker functionality |
| `worker_celery` | Processes asynchronous background tasks |

### Request Flow

```text
                   Client / Browser
                          |
                        Nginx
                          |
                   Django / Gunicorn
                          |
              +-----------+-----------+
              |                       |
          PostgreSQL                Redis
              |                  +----+----+
              |                  |         |
          Persistent DB        Cache     Celery
                                          |
                                    Background Tasks
```

### Redis Database Separation

The project uses separate Redis logical databases for different purposes:

| Redis Database | Purpose |
|---|---|
| DB 1 | Celery message broker |
| DB 2 | Django application cache |

This separation makes Redis usage easier to organize and troubleshoot.

---

## Prerequisites

Before installing the application, make sure you have the following tools installed:

- Git
- Docker
- Docker Compose plugin

Check the installed versions:

```bash
git --version
docker --version
docker compose version
```

---

## Installation and Deployment

### 1. Clone the Repository

```bash
git clone https://github.com/latifi-reza/TodoApp.git
cd TodoApp
```

### 2. Configure Environment Variables

Create or update the `.env` file in the project root directory.

```env
# Django configuration
SECRET_KEY=your_secure_secret_key
DEBUG=True

# CSRF settings
CSRF_TRUSTED_ORIGINS=http://192.168.56.204,http://localhost

# Allowed hosts
ALLOWED_HOSTS=192.168.56.204,192.168.56.1,localhost,127.0.0.1

# Database settings
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=todoapp_postgresql
DATABASE_USER=your_database_user
DATABASE_PASSWORD=your_secure_password
DATABASE_HOST=postgresql
DATABASE_PORT=5432
```

Make sure to configure the remaining required variables according to your environment.

**Important:** Never commit your production `.env` file or database credentials to Git.

### 3. Build Docker Images

Build all application images without using the build cache:

```bash
docker compose build --no-cache
```

Alternatively, build a standalone image using the Dockerfile:

```bash
docker build -t todoapp .
```

### 4. Start the Application

Start all services in detached mode:

```bash
docker compose up -d
```

Check the running containers:

```bash
docker compose ps
```

Check application logs:

```bash
docker compose logs -f
```

---

## Database Initialization

After starting the containers, initialize the Django database.

### 1. Apply Database Migrations

Migration files should already exist in the Git repository.

```bash
docker compose exec -u root backend_todoapp python manage.py migrate
```

To inspect migration status:

```bash
docker compose exec backend_todoapp python manage.py showmigrations
```

### 2. Create the Completed Status

The application requires a status named `Completed` to allow users to mark their tasks as completed.

```bash
docker compose exec -u root backend_todoapp python manage.py shell -c "from todo.models import Status; Status.objects.get_or_create(name='Completed')"
```

This command uses `get_or_create()`, so it will not create duplicate `Completed` records if one already exists.

**Note:** If your application uses other task statuses, make sure they are initialized as well.

### 3. Create a Superuser

```bash
docker compose exec -u root backend_todoapp python manage.py createsuperuser
```

Follow the instructions to enter your email and password.

### Development: Creating Migrations

When database models change during development, generate migration files:

```bash
python manage.py makemigrations
python manage.py migrate
```

Commit the generated migration files to Git before deploying the application.

---

## Accessing the Application

Once all containers are running, access the application using the following addresses:

| Service | URL |
|---|---|
| TodoApp | `http://localhost/` |
| Django Admin | `http://localhost/admin/` |
| Main REST API | `http://localhost/api/v1/` |
| Accounts REST API | `http://localhost/accounts/api/v1/` |
| Swagger Documentation | `http://localhost/swagger/` |
| Redoc Documentation | `http://localhost/redoc/` |

Replace `localhost` with your server IP address when accessing the application remotely.

---

## API Documentation

TodoApp provides REST API endpoints through Django REST Framework.

API endpoints:

```text
/api/v1/
/accounts/api/v1/
```

Interactive API documentation is available through:

- Swagger: `/swagger/`
- Redoc: `/redoc/`

You can use these interfaces to explore available endpoints and test API requests.

---

## Redis Caching

TodoApp uses Redis as a Django cache backend to reduce repeated database queries and improve application response times.

The application uses `django-redis` to integrate Django with Redis.

### 1. Django Cache Configuration

In `settings.py`:

```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://redis_todoapp:6379/2",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
        "TIMEOUT": 300,
    }
}
```

Redis DB 2 is dedicated to Django caching.

### 2. Cache Implementation

The Todo list uses a user-specific cache key.

```python
from django.core.cache import cache

class Tasklist(LoginRequiredMixin, ListView):
    model = Task
    context_object_name = "tasks"
    template_name = "todo/task_list.html"

    def get_queryset(self):
        user_id = self.request.user.id
        cache_key = f"todo_tasks_user_{user_id}"

        tasks = cache.get(cache_key)

        if tasks is None:
            tasks = list(
                Task.objects.filter(
                    author__user=self.request.user
                )
            )

            cache.set(cache_key, tasks, timeout=300)

        return tasks
```

**How it works:**

1. Django checks Redis for the user's task list.
2. If the cache exists, Django returns the cached data.
3. If the cache does not exist, Django queries PostgreSQL.
4. Django stores the result in Redis for 300 seconds.
5. Subsequent requests can retrieve the task list from Redis.

### 3. Cache Invalidation

To prevent stale data, the application uses Django signals.

Whenever a task is created, updated, or deleted, the corresponding user's cache is invalidated.

Example: `todo/signals.py`

```python
from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from todo.models import Task


def clear_task_cache(user_id):
    cache_key = f"todo_tasks_user_{user_id}"
    cache.delete(cache_key)


@receiver(post_save, sender=Task)
def task_saved(sender, instance, **kwargs):
    if instance.author_id:
        user_id = instance.author.user_id
        clear_task_cache(user_id)


@receiver(post_delete, sender=Task)
def task_deleted(sender, instance, **kwargs):
    if instance.author_id:
        user_id = instance.author.user_id
        clear_task_cache(user_id)
```

Register the signals in `todo/apps.py`:

```python
from django.apps import AppConfig


class TodoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "todo"

    def ready(self):
        import todo.signals
```

Make sure the application is registered in `INSTALLED_APPS`:

```python
"todo.apps.TodoConfig",
```

**Note:** Django signals are triggered by normal model `save()` and `delete()` operations. Bulk operations such as `QuerySet.update()` and `QuerySet.delete()` do not trigger the same model signals for every affected object. Handle cache invalidation explicitly when using bulk operations.

### 4. Test Cache from Django Shell

Open Django Shell:

```bash
docker compose exec backend_todoapp python manage.py shell
```

Set a test cache:

```python
from django.core.cache import cache

cache.set("test_cache", "Redis is working", timeout=300)
```

Read the cache:

```python
cache.get("test_cache")
```

Expected output:

```text
'Redis is working'
```

Check whether a key exists:

```python
cache.has_key("test_cache")
```

Expected output:

```text
True
```

Delete the test cache:

```python
cache.delete("test_cache")
```

Verify deletion:

```python
cache.get("test_cache")
```

Expected output:

```text
None
```

### 5. Check Todo Cache from Django Shell

```python
from django.core.cache import cache

user_id = 1
cache_key = f"todo_tasks_user_{user_id}"

cache.get(cache_key)
cache.has_key(cache_key)
```

If the Todo page has already been opened by this user, the cache should contain the task list.

### 6. Check Redis Directly Using Redis CLI

Enter the Redis container:

```bash
docker compose exec redis_todoapp redis-cli
```

Select the Django cache database:

```redis
SELECT 2
```

Find cache keys:

```redis
SCAN 0 MATCH "*todo_tasks_user_*" COUNT 100
```

Check whether the cache contains a key:

```redis
EXISTS <cache_key>
```

Check the remaining expiration time:

```redis
TTL <cache_key>
```

**Important:** Django Redis Cache uses a generated key containing a prefix and version. The actual Redis key may not be identical to the logical key used in Python.

Django cache values may also be serialized or compressed, so use Django Shell to read the actual cached Python objects.

### 7. Test Cache Invalidation

Follow these steps:

| Step | Action | Expected Result |
|---|---|---|
| 1 | Open Todo page | Tasks are fetched from PostgreSQL |
| 2 | Open Todo page again | Tasks are retrieved from Redis |
| 3 | Create a new task | User-specific cache is deleted |
| 4 | Open Todo page again | Updated tasks are fetched from PostgreSQL |
| 5 | Check Redis | A new cache entry is created |

---

## Celery Background Tasks

TodoApp integrates Celery with Redis to demonstrate asynchronous task processing.

### 1. Celery Configuration

In `settings.py`:

```python
CELERY_BROKER_URL = "redis://redis_todoapp:6379/1"

CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
```

Redis DB 1 is used as the Celery message broker.

### 2. Celery Worker

The Docker Compose service `worker_celery` runs the Celery worker:

```bash
docker compose logs -f worker_celery
```

Check running containers:

```bash
docker compose ps
```

### 3. Redis Broker Inspection

Enter Redis CLI:

```bash
docker compose exec redis_todoapp redis-cli
```

Select the Celery Redis database:

```redis
SELECT 1
```

Inspect available keys:

```redis
SCAN 0 MATCH "*" COUNT 100
```

All keys
```redis
KEYS *
```

Check Redis information:

```redis
INFO
```

**Note:** Redis DB 1 is used by Celery. Its keys and data structures are managed by Celery and should not be modified manually during normal operation.

### 4. Celery Logs

Follow worker logs:

```bash
docker compose logs -f worker_celery
```

Check worker status from the Django project:

```bash
docker compose exec backend_todoapp celery -A core inspect ping
```
see active worker
```
docker compose exec backend_todoapp celery -A core inspect active
```

```
docker compose exec backend_todoapp celery -A core inspect active_queues
```

```
docker compose exec backend_todoapp celery -A core inspect stats
```

A responsive worker should return a `pong` response.

---

## Performance Testing

The project includes Locust for performance testing.

Locust can generate artificial traffic to evaluate API response times and application behavior under different workloads.

Default Locust address:

```text
http://localhost:8089/
```

Open the Locust interface, configure the number of users and spawn rate, and start the test.

---

## Code Quality

The project includes Black and Flake8 for formatting and checking Python code.

Run the following command from the project directory:

```bash
black -l 79 . && flake8
```

---

## Useful Docker Commands

### View Running Containers

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs -f
```

### View Backend Logs

```bash
docker compose logs -f backend_todoapp
```

### View Celery Logs

```bash
docker compose logs -f worker_celery
```

### Enter the Django Container

```bash
docker compose exec backend_todoapp bash
```

### Run Django Management Commands

```bash
docker compose exec -u root backend_todoapp python manage.py showmigrations

docker compose exec -u root backend_todoapp python manage.py check
```

### Restart Services

```bash
docker compose restart
```

### Stop Services

```bash
docker compose down
```

### Rebuild and Restart

```bash
docker compose up -d --build
```

---

## Contributing

Contributions are welcome!

If you have suggestions, bug reports, or feature requests, feel free to open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

---

## Acknowledgements

Special thanks to **Ali Bigdali** for his assistance and valuable feedback during the development of this project.

---

## Future Improvements

- [ ] Refactor JavaScript code in `list.html`.
- [ ] Add more code comments.
- [ ] Expand automated unit and integration tests.
- [ ] Improve project documentation.
- [ ] Add deployment configuration for cloud platforms.
- [ ] Create a video tutorial.
