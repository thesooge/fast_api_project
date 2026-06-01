# Project API – FastAPI CRUD Example

A simple RESTful API built with **FastAPI** for managing civil construction projects.  
This project was created as a technical task for an internship application, focusing on fast learning and clean API design.

---

## 🚀 Features

- CRUD operations for projects
- FastAPI + SQLAlchemy
- SQLite database (used instead of PostgreSQL for simplicity)
- Pytest for basic API testing
- Interactive API docs with Swagger

---

## 🧱 Project Model

Each **Project** has the following fields:

- `id` (int)
- `title` (string)
- `location` (string)
- `start_date` (date)
- `budget` (float)

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| POST | `/projects` | Create a new project |
| GET | `/projects` | Get all projects |
| GET | `/projects/{id}` | Get a project by ID |
| PUT | `/projects/{id}` | Update a project |
| DELETE | `/projects/{id}` | Delete a project |

