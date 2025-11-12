# Smart Attendance System — Quick Reference Card

## 🎯 Essential Commands

### Start Development Server
```powershell
cd "C:\Users\umesh\OneDrive\Desktop\full stack\smart-attendance-system\backend"
py -3 manage.py runserver
```

### Access the Application
- **Home**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/
- **API**: http://127.0.0.1:8000/api/

---

## 📍 Main Routes

| Page | URL | Requires Login |
|------|-----|-----------------|
| Dashboard | / | No |
| Attendance List | /attendance/ | No |
| Reports | /reports/ | No |
| Mark Attendance | /mark-attendance/ | ✅ Yes |
| Login | /accounts/login/ | No |
| Logout | /accounts/logout/ | No |
| Admin Panel | /admin/ | ✅ Yes (superuser) |

---

## 📊 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/students/ | List all students |
| POST | /api/students/ | Create a student |
| GET | /api/courses/ | List all courses |
| POST | /api/courses/ | Create a course |
| GET | /api/attendance/ | List attendance records |
| POST | /api/attendance/ | Create attendance record |
| POST | /api/students/{id}/enroll_face/ | Enroll student face biometric |
| POST | /api/students/verify_face/ | Verify/identify by face |
| POST | /api/students/{id}/mark_attendance_biometric/ | Mark attendance by face |

---

## 🔐 Face Recognition System (NEW!)

### Quick Start
1. Go to: http://127.0.0.1:8000/face-recognition/
2. Upload a clear photo of your face (or use camera)
3. Click "Enroll My Face"
4. Switch to "Mark Attendance" tab
5. Upload photo again to verify
6. Select course and confirm

### Face Enrollment
**Endpoint**: `POST /api/students/{id}/enroll_face/`
```bash
curl -X POST http://127.0.0.1:8000/api/students/1/enroll_face/ \
  -F "face_image=@photo.jpg"
```

### Face Verification
**Endpoint**: `POST /api/students/verify_face/`
```bash
curl -X POST http://127.0.0.1:8000/api/students/verify_face/ \
  -F "face_image=@photo.jpg"
```

### Mark Attendance by Face
**Endpoint**: `POST /api/students/{id}/mark_attendance_biometric/`
```bash
curl -X POST http://127.0.0.1:8000/api/students/1/mark_attendance_biometric/ \
  -H "Content-Type: application/json" \
  -d '{"course_id": 1}'
```

### Photo Requirements
✅ **Good**: Front-facing, bright lighting, face 1/4-1/2 of image, minimum 200x200px  
❌ **Bad**: Profile view, dark/blurry, multiple people, covered face

### How It Works
1. Upload photo → OpenCV detects face
2. Create histogram of face region
3. Compare with enrolled students
4. Match if similarity > 30%
5. Mark attendance if matched

---

## 🗄️ Database Management

### Reset Database
```powershell
cd backend
py -3 manage.py migrate
py -3 manage.py seed_data
```

### Backup Database
```powershell
# Dump all data
py -3 manage.py dumpdata > backup.json

# Load from backup
py -3 manage.py loaddata backup.json
```

---

## 👤 User Management

### Create Superuser
```powershell
py -3 manage.py createsuperuser
```

### Access Django Shell
```powershell
py -3 manage.py shell
```

### Create User Programmatically
```python
from django.contrib.auth.models import User
User.objects.create_user('username', 'email@example.com', 'password')
```

---

## 📁 Project Layout

```
smart-attendance-system/
├── backend/                    # Django backend
│   ├── attendanceApp/         # Main app
│   │   ├── models.py          # Data models
│   │   ├── views.py           # View logic
│   │   ├── api.py             # API endpoints
│   │   ├── urls.py            # URL routing
│   │   ├── forms.py           # HTML forms
│   │   ├── admin.py           # Admin config
│   │   ├── templates/         # HTML templates
│   │   └── static/            # CSS & JS
│   ├── smartAttendance/       # Project config
│   │   ├── settings.py        # Django settings
│   │   ├── urls.py            # Project URLs
│   │   └── wsgi.py            # WSGI config
│   ├── manage.py              # Django CLI
│   ├── db.sqlite3             # Database
│   └── requirements.txt       # Dependencies
├── frontend/                  # React/Vue frontend (future)
├── USAGE_GUIDE.md             # How to use the app
└── DEVELOPMENT_GUIDE.md       # Developer documentation
```

---

## 🛠️ Common Tasks

### Add New Student
1. Go to http://127.0.0.1:8000/admin/
2. Click "Students"
3. Click "Add Student"
4. Fill in name, email, enrollment date
5. Click "Save"

**Or via API:**
```bash
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "enrollment_date": "2025-11-12"
  }'
```

### Mark Attendance
1. Log in at http://127.0.0.1:8000/accounts/login/
2. Click "Mark Attendance"
3. Select Student, Course, Date
4. Check "Present" if present, leave unchecked if absent
5. Click "Save"

### View Reports
1. Go to http://127.0.0.1:8000/reports/
2. All attendance records are displayed in a table
3. Filter by student or course manually

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| Server won't start | Run: `py -3 manage.py migrate` |
| Database errors | Delete `db.sqlite3` and run `py -3 manage.py migrate` |
| Static files not loading | Run: `py -3 manage.py collectstatic` |
| Can't access /mark-attendance/ | Log in first at /accounts/login/ |
| Get 404 on /admin/ | Create superuser: `py -3 manage.py createsuperuser` |

---

## 📚 Sample Data Included

**Students:**
- Alice Johnson (alice@example.com)
- Bob Smith (bob@example.com)
- Carol Nguyen (carol@example.com)

**Courses:**
- CS101: Introduction to Programming
- MATH01: Calculus I

**Attendance Records:**
- 15 sample records for the last 5 days

---

## 🚀 Next Steps

1. **Create test user accounts** for students
2. **Add more students** via admin panel
3. **Mark attendance** for classes
4. **View reports** to analyze attendance patterns
5. **Connect a frontend** using the REST API
6. **Deploy to production** using Gunicorn + Nginx

---

## 📞 Quick Help

**What's running?**
- Django Dev Server at http://127.0.0.1:8000/
- Database: SQLite (db.sqlite3)

**How to stop the server?**
- Press `Ctrl + C` in PowerShell

**How to restart the server?**
- Stop it (Ctrl + C)
- Run: `py -3 manage.py runserver`

---

**✅ Everything is working! Start exploring the app.**
