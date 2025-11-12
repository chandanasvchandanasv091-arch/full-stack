# Smart Attendance System — Complete Setup & Usage Guide

## ✅ System is now WORKING

Your Django Smart Attendance System is fully functional. Follow this guide to use it.

---

## 🚀 Quick Start

The server is running at **http://127.0.0.1:8000/**

### Key Features
- ✅ Dashboard with student, course, and attendance stats
- ✅ View attendance records and generate reports
- ✅ Mark attendance (login required)
- ✅ REST API for frontend integration
- ✅ User authentication (login/logout)
- ✅ Admin panel for data management

---

## 📍 URLs to Visit

### Public Pages (No Login Required)
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Dashboard (homepage) |
| http://127.0.0.1:8000/attendance/ | View all attendance records |
| http://127.0.0.1:8000/reports/ | View attendance reports |

### Authentication
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/accounts/login/ | Login page |
| http://127.0.0.1:8000/accounts/logout/ | Logout |

### Restricted Pages (Login Required)
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/mark-attendance/ | Mark attendance (staff only) |

### Admin & API
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/admin/ | Django admin panel |
| http://127.0.0.1:8000/api/ | REST API root |
| http://127.0.0.1:8000/api/students/ | API - List all students |
| http://127.0.0.1:8000/api/courses/ | API - List all courses |
| http://127.0.0.1:8000/api/attendance/ | API - List all attendance records |

---

## 🔐 Creating a Superuser (Admin Access)

To access the admin panel at `/admin/`, you need a superuser account.

Open PowerShell and run:

```powershell
Set-Location -Path "C:\Users\umesh\OneDrive\Desktop\full stack\smart-attendance-system\backend"
py -3 manage.py createsuperuser
```

Then follow the prompts to create your admin account:
```
Username: admin
Email: admin@example.com
Password: (enter a secure password)
```

Log in to `/admin/` with these credentials.

---

## 👤 Test User Accounts

The system comes with 3 sample students already seeded:

| Student | Email | Password |
|---------|-------|----------|
| Alice Johnson | alice@example.com | (set your own) |
| Bob Smith | bob@example.com | (set your own) |
| Carol Nguyen | carol@example.com | (set your own) |

To create login accounts for these students:
1. Go to `/admin/`
2. Click "Users" in the left sidebar
3. Create new users with usernames: `alice`, `bob`, `carol`
4. Set passwords for each user

---

## 📊 Sample Data

The system is pre-populated with:
- **Students**: Alice Johnson, Bob Smith, Carol Nguyen
- **Courses**: CS101 (Programming), MATH01 (Calculus)
- **Attendance Records**: 15 sample records for the last 5 days

View this data at:
- Dashboard: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/

---

## 🧪 Testing Workflow

### 1. View Dashboard (No Login)
```
Visit: http://127.0.0.1:8000/
Expected: See "Welcome to Smart Attendance System" with stats
```

### 2. View Attendance List (No Login)
```
Visit: http://127.0.0.1:8000/attendance/
Expected: See table with student names, courses, dates, and status
```

### 3. Try to Mark Attendance (Will Redirect to Login)
```
Visit: http://127.0.0.1:8000/mark-attendance/
Expected: Redirected to login page (http://127.0.0.1:8000/accounts/login/)
```

### 4. Log In
```
At login page, enter superuser credentials or any user account
Click "Log in"
Expected: Redirected back to dashboard
```

### 5. Mark Attendance (After Login)
```
Visit: http://127.0.0.1:8000/mark-attendance/
Expected: Form with Student, Course, Date, and Status fields
Fill form and click "Save"
Expected: Redirected to attendance list with your new record
```

### 6. Access API (Optional - for frontend developers)
```
Visit: http://127.0.0.1:8000/api/
Expected: DRF browsable API showing available endpoints
```

---

## 📂 Project Structure

```
backend/
├── attendanceApp/
│   ├── migrations/          # Database migrations
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py  # Sample data generator
│   ├── static/
│   │   └── css/
│   │       └── style.css     # Modern styling
│   ├── templates/
│   │   ├── base.html         # Base layout template
│   │   ├── dashboard.html
│   │   ├── attendance_list.html
│   │   ├── mark_attendance.html
│   │   ├── reports.html
│   │   └── registration/
│   │       ├── login.html
│   │       └── logged_out.html
│   ├── models.py             # Student, Course, Attendance models
│   ├── views.py              # View functions
│   ├── api.py                # DRF serializers & viewsets
│   ├── forms.py              # Django forms
│   ├── urls.py               # App URL routes
│   ├── admin.py              # Admin panel configuration
│   └── ...
├── smartAttendance/
│   ├── settings.py           # Django settings
│   ├── urls.py               # Project URL routes
│   └── wsgi.py
├── manage.py                 # Django CLI
├── db.sqlite3               # SQLite database
└── requirements.txt         # Python dependencies
```

---

## 🐛 Troubleshooting

### Error: "Invalid block tag on line X: 'static'"
- **Fix**: Make sure all templates have `{% load static %}` at the top
- **Status**: ✅ Already fixed in this project

### Error: "ModuleNotFoundError: No module named 'django'"
- **Fix**: Install dependencies: `pip install -r requirements.txt`
- **Status**: ✅ Already installed

### Server won't start or shows errors
- **Fix**: Check that the database exists: `py -3 manage.py migrate`
- **Status**: ✅ Already done

### Can't access `/mark-attendance/` page
- **Expected Behavior**: Redirects to login if not authenticated (this is correct!)
- **Fix**: Log in first at `/accounts/login/`

---

## 📝 API Examples (for frontend developers)

### Get all students
```bash
curl http://127.0.0.1:8000/api/students/
```

### Get all courses
```bash
curl http://127.0.0.1:8000/api/courses/
```

### Get all attendance records
```bash
curl http://127.0.0.1:8000/api/attendance/
```

### Create new attendance (POST request)
```bash
curl -X POST http://127.0.0.1:8000/api/attendance/ \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": 1,
    "course_id": 1,
    "date": "2025-11-12",
    "status": true
  }'
```

---

## 🛑 Stopping the Server

To stop the Django dev server:

**In PowerShell:**
```powershell
Press Ctrl + C
or
Press Ctrl + Break
```

---

## 🚀 Next Steps

### To Continue Development
1. Add more students via admin or API
2. Create user accounts for students
3. Mark attendance for multiple classes
4. Generate reports by date range or student
5. Deploy to production (use Gunicorn + Nginx)

### To Connect a Frontend
- Use the REST API at `/api/` endpoints
- Frontend can be React, Vue, Angular, or vanilla JavaScript
- Example: `fetch('http://127.0.0.1:8000/api/attendance/')` to get attendance data

### To Add More Features
- Student profiles with photos
- SMS/Email notifications
- Barcode/QR code attendance scanning
- Mobile app integration
- Analytics and advanced reporting

---

## 📞 Support

**Server Running**: http://127.0.0.1:8000/
**Admin Panel**: http://127.0.0.1:8000/admin/
**Database**: `backend/db.sqlite3`

For any issues, check the terminal output where the server is running for error messages.

---

**✅ Your Smart Attendance System is ready to use!**
