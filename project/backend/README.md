# TaskFlow Backend

Flask REST API with MySQL, Redis, JWT Auth, and Role-Based Access Control.

## Quick Start

```bash
cp .env.example .env
# Fill in your MySQL credentials and secret keys

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set up database
mysql -u root -p < schema.sql

python run.py
```

API available at `http://localhost:5000/api/v1`

## Project Structure

```
app/
├── routes/       HTTP request/response handlers
├── services/     Business logic
├── queries/      Raw SQL execution
├── validators/   Marshmallow input schemas
├── middleware/   JWT & role decorators
├── utils/        JWT, bcrypt, response helpers
├── database/     MySQL pool + Redis client
└── config/       Environment settings
```

## Making an Admin

After registering via the API, run this in MySQL:

```sql
UPDATE users SET role = 'admin' WHERE email = 'your@email.com';
```
