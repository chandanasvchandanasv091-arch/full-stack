# Smart Attendance System — backend

This is a minimal Django backend for the Smart Attendance System used for local development.

Quick setup (Windows PowerShell):

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run migrations and seed sample data

```powershell
python manage.py migrate
python manage.py seed_data
```

4. Run the dev server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the app. Admin is at /admin/ (create a superuser with `python manage.py createsuperuser`).
