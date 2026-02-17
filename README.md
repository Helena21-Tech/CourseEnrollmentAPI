# Project Exam: Course Enrollment Management API

## Design and Test a Course Enrollment Management API Using FastAPI

A lightweight FastAPI backend for managing students, courses, and enrollments using in-memory storage.  
This project demonstrates RESTful API design, role-based access control, service-layer architecture, and automated testing.

---

## 📌 Project Overview

This API implements a simple **course enrollment system** with the following features:

### Core Capabilities

- Public access to course information
- User roles: **student** and **admin**
- Role-based restrictions on sensitive operations
- Student enrollment and deregistration
- Admin-only enrollment management
- In-memory data storage (no database)
- Service-layer business logic
- Automated API tests with pytest

The project emphasizes:

- Clean architecture
- Dependency-based authorization
- Validation
- Relationship handling (users ↔ courses ↔ enrollments)
- Test-driven development principles

---

## 📁 Project Structure

.
├── app/
│ ├── **init**.py
│ │
│ ├── main.py
│ │
│ ├── api/
│ │ ├── **init**.py
│ │ ├── deps.py
│ │ │
│ │ └── v1/
│ │ ├── **init**.py
│ │ ├── user.py
│ │ ├── course.py
│ │ └── enrollment.py
│ │
│ ├── schemas/
│ │ ├── **init**.py
│ │ ├── user.py
│ │ ├── course.py
│ │ └── enrollment.py
│ │
│ ├── services/
│ │ ├── **init**.py
│ │ ├── user.py
│ │ ├── course.py
│ │ └── enrollment.py
│ │
│ └── core/
│ ├── **init**.py
│ └── db.py
│
├── tests/
│ ├── **init**.py
│ ├── conftest.py
│ │
│ └── api/
│ ├── **init**.py
│ ├── test_user.py
│ ├── test_course.py
│ └── test_enrollment.py
│
└── requirements.txt

All application modules live inside the `app` directory, each with its own `__init__.py`.

Tests live in the root `tests` directory.

---

## ⚙️ Requirements

- Python 3.10+
- pip

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <project-folder>
2. Create virtual environment
python -m venv venv
Activate it:

macOS / Linux
source venv/bin/activate
Windows
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
▶️ Running the API
From the project root:

uvicorn app.main:app --reload
Server will start at:

http://127.0.0.1:8000
📖 Interactive API Docs
Once running, open:

Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc
🔐 Roles
Student
View courses

Enroll in courses

Deregister from courses

Admin
View all enrollments per course

Force deregister students

Perform restricted operations

Role enforcement is handled via FastAPI dependencies.

🧪 Running Tests
From the project root:

pytest
To see verbose output:

pytest -v
🧠 Architectural Flow
Request
 ↓
Dependencies (auth / role)
 ↓
Routes
 ↓
Services
 ↓
In-memory DB
Business logic lives in services, while routes remain thin.

✅ Key Design Decisions
In-memory dictionaries used instead of database

Role checks implemented using FastAPI Depends

Service layer separates business logic

Pytest used for endpoint testing

Modular structure for scalability

📦 Dependencies (typical)
fastapi

uvicorn

pydantic

pytest

httpx

See requirements.txt for exact versions.

✨ Future Improvements (Optional)
JWT authentication

SQLAlchemy integration

Pagination

Background tasks

Caching

Dockerization

👤 Author
Built as part of a project exam on RESTful API design using FastAPI.
```
# CourseEnrollmentAPI
