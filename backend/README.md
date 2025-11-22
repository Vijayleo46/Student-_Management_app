# Django Backend - Student Management System

This backend provides JWT auth and APIs for Students, Courses and Enrollments.

Quick start (Windows PowerShell):

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install requirements:

```powershell
pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py migrate
```

4. Create a superuser (optional):

```powershell
python manage.py createsuperuser
```

5. Run dev server:

```powershell
python manage.py runserver
```

API endpoints:
- POST `/api/auth/token/` : obtain JWT token (username & password)
- POST `/api/auth/register/` : register a new user
- Students: `/api/students/` (auth required)
- Courses: `/api/courses/` (auth required)
- Enrollments: `/api/enrollments/` (auth required)

For enrollment in bulk: POST to `/api/enrollments/` with `student_id` and `course_ids` (list).
