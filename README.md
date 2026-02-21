# FocusFlow - SaaS Task Manager

FocusFlow is a modern, Dockerized SaaS Task Management application built with Django, HTMX, and Celery. It provides a seamless, interactive experience for managing projects and tasks with intelligent prioritization.

## 🚀 Features

- **Interactive Dashboard**: Manage tasks and projects without full page reloads using HTMX.
- **Project Organization**: Create and archive projects to keep your workspace clean.
- **Task Management**: Full CRUD for tasks with status filtering (To Do, In Progress, Done).
- **Intelligent Prioritization**: Heuristic-based priority calculation based on deadlines and complexity.
- **Async Processing**: Background job processing with Celery and Redis for tasks like notifications.
- **Audit Logging**: Comprehensive audit trails for task and project changes.
- **Modern UI**: Styled with Tailwind CSS for a premium, responsive feel.

## 🛠 Tech Stack

- **Backend**: Python 3.11, Django 6.0
- **Frontend**: Django Templates, HTMX, Tailwind CSS
- **Database**: PostgreSQL 15
- **Task Queue**: Celery, Redis
- **Containerization**: Docker, Docker Compose

## 🚦 Getting Started

### Prerequisites

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

### Installation & Setup

1. **Clone the repository**:

   ```bash
   git clone https://github.com/karmauh/focusFlow.git
   cd focusFlow
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the root directory (refer to `.env.example` if available or use the following):

   ```ini
   SECRET_KEY=your-secret-key
   DEBUG=True
   POSTGRES_DB=taskmanager
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=postgres
   POSTGRES_HOST=db
   POSTGRES_PORT=5432
   CELERY_BROKER_URL=redis://redis:6379/0
   CELERY_RESULT_BACKEND=redis://redis:6379/0
   ```

3. **Build and Start Containers**:

   ```bash
   docker-compose up --build -d
   ```

4. **Run Migrations**:

   ```bash
   docker-compose exec web python manage.py migrate
   ```

5. **Create a Superuser**:

   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

6. **Access the Application**:
   Open your browser and navigate to `http://localhost:8000`.

## 🧪 Testing

Run the test suite using:

```bash
docker-compose exec web python manage.py test
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
