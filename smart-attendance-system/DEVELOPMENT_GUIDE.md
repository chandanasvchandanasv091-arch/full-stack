# Smart Attendance System — Developer Guide

Complete development setup and architecture documentation.

---

## 📋 Table of Contents

1. [Project Architecture](#project-architecture)
2. [Development Environment Setup](#development-environment-setup)
3. [Database Schema](#database-schema)
4. [API Documentation](#api-documentation)
5. [Adding New Features](#adding-new-features)
6. [Deployment](#deployment)

---

## 🏗️ Project Architecture

### Technology Stack
- **Backend**: Django 4.2 + Django REST Framework
- **Database**: SQLite (development), can use PostgreSQL in production
- **Frontend**: HTML5 + CSS3 (Bootstrap-like styling)
- **Python Version**: 3.8+

### Core Components

```
Smart Attendance System
├── Frontend (Presentation Layer)
│   ├── Templates (HTML + Django Template Language)
│   ├── Static Files (CSS + JavaScript)
│   └── Bootstrap Pages
│
├── Backend (Application Layer)
│   ├── Views (Business Logic)
│   ├── Models (Data Models)
│   ├── Forms (Input Validation)
│   ├── Serializers (API Data Format)
│   └── ViewSets (API Endpoints)
│
└── Database Layer
    ├── Student Table
    ├── Course Table
    └── Attendance Table
```

---

## 🔧 Development Environment Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Step 1: Navigate to Backend Directory

```powershell
Set-Location -Path "C:\Users\umesh\OneDrive\Desktop\full stack\smart-attendance-system\backend"
```

### Step 2: Create Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

**Note**: If you see an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Run Migrations

```powershell
python manage.py migrate
```

### Step 6: Load Sample Data

```powershell
python manage.py seed_data
```

### Step 7: Create Superuser

```powershell
python manage.py createsuperuser
```

### Step 8: Run Development Server

```powershell
python manage.py runserver
```

Server runs at: **http://127.0.0.1:8000/**

---

## 📊 Database Schema

### Student Model
```python
class Student(models.Model):
    first_name      CharField(max_length=50)
    last_name       CharField(max_length=50)
    email           EmailField(unique=True)
    enrollment_date DateField()
```

### Course Model
```python
class Course(models.Model):
    name        CharField(max_length=100)
    code        CharField(max_length=10, unique=True)
    description TextField(blank=True)
```

### Attendance Model
```python
class Attendance(models.Model):
    student     ForeignKey(Student, on_delete=CASCADE)
    course      ForeignKey(Course, on_delete=CASCADE)
    date        DateField()
    status      BooleanField(default=False)  # True=Present, False=Absent
    
    Meta:
        unique_together = ('student', 'course', 'date')
```

### Entity Relationship Diagram
```
Student (1) ──── (many) Attendance ──── (many) Course
   id                      id                      id
   first_name              student_id             code
   last_name               course_id              name
   email                   date
   enrollment_date         status
```

---

## 🔌 API Documentation

### Base URL
```
http://127.0.0.1:8000/api/
```

### Endpoints

#### 1. Students API

**List all students**
```
GET /api/students/
```

Response:
```json
[
  {
    "id": 1,
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice@example.com",
    "enrollment_date": "2025-10-13"
  }
]
```

**Create a student**
```
POST /api/students/
```

Body:
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "enrollment_date": "2025-11-12"
}
```

**Get a specific student**
```
GET /api/students/{id}/
```

**Update a student**
```
PUT /api/students/{id}/
```

**Delete a student**
```
DELETE /api/students/{id}/
```

---

#### 2. Courses API

**List all courses**
```
GET /api/courses/
```

**Create a course**
```
POST /api/courses/
```

Body:
```json
{
  "name": "Web Development",
  "code": "WEB01",
  "description": "Learn web development"
}
```

---

#### 3. Attendance API

**List all attendance records**
```
GET /api/attendance/
```

Response:
```json
[
  {
    "id": 1,
    "student": {
      "id": 1,
      "first_name": "Alice",
      "last_name": "Johnson",
      "email": "alice@example.com",
      "enrollment_date": "2025-10-13"
    },
    "course": {
      "id": 1,
      "name": "Programming",
      "code": "CS101",
      "description": "Basic programming concepts"
    },
    "date": "2025-11-12",
    "status": true
  }
]
```

**Create attendance record**
```
POST /api/attendance/
```

Body:
```json
{
  "student_id": 1,
  "course_id": 1,
  "date": "2025-11-12",
  "status": true
}
```

---

## ➕ Adding New Features

### Example 1: Add a Teacher Model

1. **Update models.py**:
```python
class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

2. **Run migrations**:
```powershell
python manage.py makemigrations
python manage.py migrate
```

3. **Add to admin.py**:
```python
from .models import Teacher

admin.site.register(Teacher)
```

4. **Add API serializer in api.py**:
```python
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['id', 'first_name', 'last_name', 'email', 'department']

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
```

5. **Register in urls.py**:
```python
router.register(r'teachers', TeacherViewSet)
```

### Example 2: Add Login Required to Dashboard

```python
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    # ... view code
```

### Example 3: Add Filtering to Attendance API

```python
class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('student', 'course').all()
    serializer_class = AttendanceSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'course', 'date', 'status']
```

Then use: `GET /api/attendance/?student=1&course=1&date=2025-11-12`

---

## 🚀 Deployment

### For Production (Gunicorn + Nginx)

1. **Install Gunicorn**:
```powershell
pip install gunicorn
```

2. **Create Gunicorn service**:
```powershell
gunicorn smartAttendance.wsgi:application --bind 0.0.0.0:8000
```

3. **Update settings.py for production**:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECURE_SSL_REDIRECT = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
```

4. **Use PostgreSQL instead of SQLite**:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'attendance_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

5. **Collect static files**:
```powershell
python manage.py collectstatic
```

---

## 📝 Common Django Commands

```powershell
# Create new app
python manage.py startapp app_name

# Create migrations for changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run custom management command
python manage.py seed_data

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Check for issues
python manage.py check

# Collect static files (production)
python manage.py collectstatic

# Dump data from database
python manage.py dumpdata > backup.json

# Load data into database
python manage.py loaddata backup.json
```

---

## 🔍 Debugging Tips

1. **Check Django logs** (displayed in terminal where server runs)
2. **Use `print()` statements** in views/models for debugging
3. **Access Django shell** to test queries:
```powershell
python manage.py shell
```

4. **View all SQL queries**:
```python
from django.db import connection
print(connection.queries)
```

5. **Check templates for errors**: Add `{% debug %}` in templates to see context

---

## 📦 Dependencies

See `requirements.txt` for all dependencies:

```
Django>=4.2,<5.0
djangorestframework>=3.12,<4.0
django-cors-headers>=3.7,<4.0
Pillow>=10.0,<11.0
python-decouple>=3.4,<4.0
django-filter>=2.4,<3.0
```

---

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Django Models](https://docs.djangoproject.com/en/stable/topics/db/models/)

---

**Happy coding! 🚀**
