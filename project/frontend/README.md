# TaskFlow Frontend

React.js frontend for the TaskFlow REST API.

## Quick Start

```bash
npm install
npm start
```

App available at `http://localhost:3000`

## Pages

- `/register` — Create a new account
- `/login` — Sign in with email and password
- `/dashboard` — View, create, update and delete tasks. Admins also see all users and all tasks.

## Environment

Create a `.env` file in the frontend root if your API runs on a non-default port:

```
REACT_APP_API_URL=http://localhost:5000/api/v1
```

## Structure

```
src/
├── pages/        Register, Login, Dashboard
├── components/   TaskCard, Toast, ProtectedRoute
├── api/          Axios calls (auth, tasks, admin)
├── context/      AuthContext (JWT + user state)
└── styles/       Global CSS design system
```
