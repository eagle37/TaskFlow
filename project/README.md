# TaskFlow — Scalable REST API with Auth & RBAC

A production-grade full-stack task management system built with **Flask**, **MySQL**, **Redis**, and **React.js**. Features JWT authentication, role-based access control, Redis caching, connection pooling, and a clean modular architecture designed for horizontal scalability.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [API Routes](#api-routes)
- [Database Schema](#database-schema)
- [Security](#security)
- [Caching Strategy](#caching-strategy)
- [Scalability](#scalability)
- [Setup Instructions](#setup-instructions)
- [Environment Variables](#environment-variables)
- [Future Improvements](#future-improvements)

---

## Project Overview

TaskFlow is a REST API system that demonstrates:

- Secure user authentication with bcrypt password hashing and JWT tokens
- Role-based access control (USER and ADMIN roles)
- Full CRUD operations on Tasks with ownership enforcement
- Redis caching for read-heavy endpoints with automatic invalidation
- MySQL database with connection pooling via DBUtils
- A clean React.js frontend with protected routes and real-time feedback
- Versioned API endpoints (`/api/v1/...`)

---

## Tech Stack

**Backend**
- Python 3.10+
- Flask 3.x
- MySQL (raw SQL, no ORM)
- Redis (caching layer)
- PyJWT (JWT authentication)
- bcrypt (password hashing)
- Marshmallow (request validation)
- DBUtils (connection pooling)
- flask-cors

**Frontend**
- React.js 18
- React Router v6
- Axios (with interceptors)
- Context API (auth state)

---

## Architecture

```
backend/
├── app/
│   ├── routes/          # HTTP handlers only (request/response)
│   ├── services/        # Business logic layer
│   ├── queries/         # Raw SQL execution
│   ├── validators/      # Marshmallow schemas
│   ├── middleware/      # JWT & role decorators
│   ├── utils/           # JWT, password, response helpers
│   ├── database/        # Connection pool + Redis client
│   └── config/          # Environment-based settings
├── schema.sql
├── requirements.txt
├── run.py
└── .env.example

frontend/
├── src/
│   ├── pages/           # Register, Login, Dashboard
│   ├── components/      # TaskCard, Toast, ProtectedRoute
│   ├── api/             # Axios calls per domain
│   ├── context/         # AuthContext
│   └── styles/          # Global CSS design system
└── package.json
```

**Separation of Concerns:**
- **Routes** handle only HTTP request parsing and response formatting
- **Services** contain all business logic and orchestration
- **Queries** handle only raw SQL execution against MySQL
- **Middleware** decorators are reusable and composable

---

## API Routes

All routes are versioned under `/api/v1`.

### Auth

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/v1/auth/register` | None | Register new user |
| POST | `/api/v1/auth/login` | None | Login, receive JWT |

### Tasks

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/v1/tasks` | USER | Create task |
| GET | `/api/v1/tasks` | USER | Get own tasks (cached) |
| GET | `/api/v1/tasks/:id` | USER | Get single task |
| PUT | `/api/v1/tasks/:id` | USER | Update own task |
| DELETE | `/api/v1/tasks/:id` | USER | Delete own task |

### Admin

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/v1/admin/users` | ADMIN | Get all users |
| GET | `/api/v1/admin/tasks` | ADMIN | Get all tasks (cached) |
| DELETE | `/api/v1/admin/tasks/:id` | ADMIN | Delete any task |

### System

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/v1/health` | None | Health check |

---

## Database Schema

```sql
users (id, username, email, password_hash, role, created_at)
tasks (id, title, description, completed, user_id → users.id, created_at)
```

- Foreign key with `ON DELETE CASCADE` on `tasks.user_id`
- Indexes on `email`, `username`, `role`, `user_id`, `completed`

---

## Security

- **Password hashing**: bcrypt with cost factor 12 (irreversible)
- **JWT**: Signed with HS256, configurable expiration (default 24h)
- **Role enforcement**: Separate `token_required` and `admin_required` middleware decorators
- **Input validation**: Marshmallow schemas reject malformed/missing fields with 422
- **Ownership checks**: Users cannot read/modify tasks of other users
- **No sensitive data leakage**: `password_hash` never returned in API responses
- **CORS**: Configured per-origin for production readiness

---

## Caching Strategy

Redis is used for read-heavy GET endpoints:

| Cache Key | TTL | Invalidated On |
|-----------|-----|----------------|
| `tasks:user:{user_id}` | 300s | create, update, delete |
| `tasks:admin:all` | 300s | any task create, update, delete |

Cache failures are silent (try/except) — the system degrades gracefully to direct DB queries if Redis is unavailable.

---

## Scalability

### Modular Architecture
Each layer (routes, services, queries) is independently replaceable. New entities can be added by creating a new file in each layer without touching existing code.

### Stateless JWT Authentication
No server-side session storage. Any instance can validate any token using the shared `JWT_SECRET_KEY`. This enables true horizontal scaling — add more Flask instances behind a load balancer with zero coordination overhead.

### Redis Caching
Shared Redis cache means all horizontal instances benefit from cached reads. Cache invalidation uses key-pattern deletion (`tasks:user:*`) so adding new instances doesn't cause stale cache issues.

### Database Connection Pooling
DBUtils `PooledDB` maintains a pool of persistent MySQL connections per process (configurable via `DB_POOL_SIZE`). This avoids the overhead of establishing a new connection per request.

### Horizontal Scalability
```
[Client] → [Load Balancer] → [Flask Instance 1]
                           → [Flask Instance 2]  → [MySQL Primary]
                           → [Flask Instance 3]  → [Redis]
```

All instances share the same MySQL and Redis, with no local state.

### Future Microservices Migration
The service layer boundary (`auth_service`, `task_service`, `admin_service`) maps directly to potential microservices. Each service communicates only through defined interfaces — extraction requires replacing the function import with an HTTP/gRPC call.

---

## Setup Instructions

### Prerequisites

- Python 3.10+
- MySQL 8.0+
- Redis 7+
- Node.js 18+

### MySQL Setup

```bash
mysql -u root -p < backend/schema.sql
```

To create an admin user after registration, run:
```sql
UPDATE users SET role = 'admin' WHERE email = 'your@email.com';
```

### Redis Setup

```bash
# macOS
brew install redis && brew services start redis

# Ubuntu
sudo apt install redis-server && sudo systemctl start redis

# Verify
redis-cli ping  # Should return PONG
```

### Backend Setup

```bash
cd backend
cp .env.example .env
# Edit .env with your MySQL credentials and secrets

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Backend runs on `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs on `http://localhost:3000`

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key | (required) |
| `JWT_SECRET_KEY` | JWT signing key | (required) |
| `JWT_EXPIRATION_HOURS` | Token lifetime | `24` |
| `DB_HOST` | MySQL host | `localhost` |
| `DB_PORT` | MySQL port | `3306` |
| `DB_USER` | MySQL username | `root` |
| `DB_PASSWORD` | MySQL password | (required) |
| `DB_NAME` | Database name | `taskflow_db` |
| `DB_POOL_SIZE` | Connection pool size | `10` |
| `REDIS_HOST` | Redis host | `localhost` |
| `REDIS_PORT` | Redis port | `6379` |
| `REDIS_PASSWORD` | Redis password | (empty) |
| `CACHE_TTL` | Cache TTL in seconds | `300` |
| `FLASK_ENV` | Environment | `development` |

---

## Future Improvements

- **Docker & Docker Compose** for containerized one-command setup
- **Swagger/OpenAPI** auto-generated documentation with Flask-RESTX
- **Rate limiting** with Flask-Limiter + Redis backend
- **Refresh tokens** for seamless JWT renewal
- **Email verification** on registration
- **Pagination** on list endpoints with cursor-based approach
- **Logging** with structured JSON logs (structlog)
- **Task priorities and due dates** as entity extensions
- **WebSocket** notifications for real-time task updates
- **CI/CD pipeline** with GitHub Actions
- **Prometheus metrics** endpoint for observability
