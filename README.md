# TodoApp – Django Task Management Application

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2-green.svg)
![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)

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
- [Background Tasks](#background-tasks)
- [Performance Testing](#performance-testing)
- [Code Quality](#code-quality)
- [Useful Docker Commands](#useful-docker-commands)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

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

Main services:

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
                        |
                     Nginx
                        |
                        |
                 Django / Gunicorn
                        |
              +---------+---------+
              |                   |
          PostgreSQL            Redis
                                  |
                               Celery
                                  |
                            Background Tasks
```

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

Configure the required application settings, including:

```env
# Secret key for Django
SECRET_KEY=

# Debug flag
DEBUG=True

#CSRF settings
CSRF_TRUSTED_ORIGINS=http://192.168.56.204,http://localhost

ALLOWED_HOSTS=192.168.56.204,192.168.56.1,localhost,127.0.0.1

# Database settings
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=todoapp_postgresql
DATABASE_USER=your_database_user
DATABASE_PASSWORD=your_secure_password
DATABASE_HOST=postgresql
DATABASE_PORT=5432
```

Make sure to configure the remaining required variables, such as `SECRET_KEY` and `CSRF_TRUSTED_ORIGINS`, according to your environment.

**Important:** Never commit your production `.env` file or database credentials to Git.

### 3. Build Docker Images

Build all application images without using the build cache:

```bash
docker compose build --no-cache
```

Alternatively, to build a standalone image using the Dockerfile:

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

### 1. Create Database Migrations

```bash
docker compose exec -u root backend_todoapp python manage.py makemigrations
```

### 2. Apply Database Migrations

```bash
docker compose exec -u root backend_todoapp python manage.py migrate
```

### 3. Create the Completed Status

The application requires a status named `Completed` to allow users to mark their tasks as completed.

Create it using Django Shell:

```bash
docker compose exec -u root backend_todoapp python manage.py shell -c "from todo.models import Status; Status.objects.get_or_create(name='Completed')"
```

This command uses `get_or_create()`, so it will not create duplicate `Completed` records if one already exists.

**Note:** If your application uses other task statuses, make sure they are initialized as well.

### 4. Create a Superuser

Create an administrator account to access the Django Admin panel:

```bash
docker compose exec -u root backend_todoapp python manage.py createsuperuser
```

Follow the instructions to enter your email and password.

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

## Background Tasks

The project integrates Celery and Redis to demonstrate asynchronous task processing.

- Redis acts as the message broker.
- Celery workers execute background tasks.
- Django applications can submit tasks to Celery without blocking normal HTTP requests.

Check Celery worker logs:

```bash
docker compose logs -f worker_celery
```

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
