# VetAI — Pet Health Chatbot (Django Edition)

A full-stack Django 5.2.5 application for AI-powered pet health consultations.

## Architecture

```
Django 5.2.5 + DRF + PostgreSQL + pgvector
├── Django Templates (SSR) + TailwindCSS CDN + Vanilla JS
├── Django REST Framework (JSON API)
├── JWT Authentication (Simple JWT)
└── Groq LLM + ViT Image Model + RAG (pgvector)
```

## Project Structure

```
pet-health-chatbot-django/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment template
│
├── config/                      # Django project config
│   ├── settings.py              # All settings (DB, JWT, Groq, etc.)
│   ├── urls.py                  # Root URL routing
│   ├── wsgi.py                  # WSGI entry point
│   └── asgi.py                  # ASGI entry point
│
├── users/                       # Authentication app
│   ├── models.py                # Custom User model (UUID PK, email auth)
│   ├── serializers.py           # Register/Login/Profile serializers
│   ├── views_api.py             # JWT auth API views
│   ├── views_pages.py           # Login/Register page views (SSR)
│   ├── urls_api.py              # /api/v1/auth/* endpoints
│   ├── urls_pages.py            # /login/, /register/ pages
│   └── admin.py                 # User admin
│
├── chat/                        # Chat application
│   ├── models.py                # Session, Message, Diagnosis, Treatment, Embedding
│   ├── serializers.py           # DRF serializers
│   ├── views_api.py             # REST API views (sessions, messages, streaming)
│   ├── views_pages.py           # Chat page view (SSR)
│   ├── urls.py                  # /api/v1/chat/* endpoints
│   ├── urls_pages.py            # / (chat index) page
│   ├── admin.py                 # Model admin
│   └── management/commands/     # seed_treatments command
│
├── services/                    # Business logic layer (no Django deps)
│   ├── chat_service.py          # Orchestrator — coordinates LLM + image
│   ├── llm_service.py           # Groq API integration (sync)
│   ├── image_service.py         # Image classification (sync)
│   ├── rag_service.py           # pgvector RAG (sync)
│   ├── disease_mapping.py       # Veterinary knowledge base
│   └── ml/
│       └── image_model.py       # ViT model inference
│
├── templates/                   # Django Templates (replaces Next.js)
│   ├── base.html                # Base layout (Tailwind CDN, fonts, Lucide)
│   ├── auth/
│   │   ├── login.html           # Login page
│   │   └── register.html        # Register page
│   └── chat/
│       └── index.html           # Main chat UI
│
├── static/                      # Static assets
│   ├── css/
│   │   └── styles.css           # Material Design CSS + custom styles
│   └── js/
│       └── chat.js              # Vanilla JS (replaces React state/fetch)
│
├── media/                       # User-uploaded files
├── uploads/                     # Chat image uploads
└── data/                        # ML model checkpoints
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/auth/register/` | Register new user → JWT tokens |
| `POST` | `/api/v1/auth/login/` | Login → JWT tokens |
| `POST` | `/api/v1/auth/token/refresh/` | Refresh access token |
| `GET`  | `/api/v1/auth/me/` | Get current user profile |

### Chat

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/chat/sessions` | Create new chat session |
| `GET`  | `/api/v1/chat/sessions` | List user's sessions |
| `GET`  | `/api/v1/chat/sessions/{id}` | Get session details |
| `DELETE` | `/api/v1/chat/sessions/{id}` | Delete session |
| `POST` | `/api/v1/chat/sessions/{id}/send` | Send message → AI response |
| `POST` | `/api/v1/chat/sessions/{id}/stream` | Send message → SSE streaming |
| `GET`  | `/api/v1/chat/sessions/{id}/messages` | Get all messages |
| `GET`  | `/api/v1/chat/sessions/{id}/diagnosis` | Get latest diagnosis |
| `GET`  | `/api/v1/health` | Health check |

## Setup Instructions

### Prerequisites

- Python 3.12+
- PostgreSQL 16+ with `pgvector` extension
- Groq API key ([console.groq.com](https://console.groq.com/keys))

### 1. Clone and navigate

```bash
cd pet-health-chatbot-django
```

### 2. Create virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment

```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your values:
# - Set a strong SECRET_KEY
# - Set your DATABASE_URL
# - Set your GROQ_API_KEY
```

### 5. Set up PostgreSQL with pgvector

```sql
-- Connect to PostgreSQL
psql -U postgres

-- Create database
CREATE DATABASE vetai_django;

-- Connect to the database
\c vetai_django

-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;
```

### 6. Run migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
# Use your email as the identifier
```

### 8. Seed treatment data

```bash
python manage.py seed_treatments
```

### 9. Run the development server

```bash
python manage.py runserver
```

The app will be available at: **http://localhost:8000**

- Login page: http://localhost:8000/login/
- Register page: http://localhost:8000/register/
- Chat interface: http://localhost:8000/ (requires login)
- Admin: http://localhost:8000/admin/
- API health: http://localhost:8000/api/v1/health

### 10. Docker (optional)

```bash
# Using the existing docker-compose.yml for PostgreSQL:
docker-compose up -d postgres

# Or create a new PostgreSQL container:
docker run -d --name vetai-pg \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=vetai_django \
  -p 5432:5432 \
  pgvector/pgvector:pg16
```

## Authentication Flow

1. **Register** via `/register/` or `POST /api/v1/auth/register/`
2. **Login** via `/login/` or `POST /api/v1/auth/login/`
3. Receive **access_token** (1 hour) and **refresh_token** (7 days)
4. Include `Authorization: Bearer <access_token>` in all API requests
5. The vanilla JS frontend stores tokens in `sessionStorage` and auto-refreshes

## Key Differences from the Original

| Original | New (Django) |
|----------|--------------|
| FastAPI | Django 5.2.5 + DRF |
| Next.js (React) | Django Templates + Vanilla JS |
| SQLAlchemy (async) | Django ORM (sync) |
| Pydantic schemas | DRF Serializers |
| X-User-ID header auth | JWT + Bearer tokens |
| Tailwind via npm | Tailwind via CDN |
| TypeScript | Vanilla JavaScript |
| react-markdown | Custom JS formatting |

## Production Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Generate a strong `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Run `python manage.py collectstatic`
- [ ] Use `gunicorn config.wsgi` behind nginx
- [ ] Enable HTTPS
- [ ] Set up PostgreSQL with strong passwords
- [ ] Configure proper CORS origins
