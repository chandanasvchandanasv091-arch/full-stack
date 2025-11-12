#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartAttendance.settings')
django.setup()

from django.contrib.auth.models import User

# Delete existing admin user if it exists
User.objects.filter(username='admin').delete()

# Create new superuser
User.objects.create_superuser('admin', 'admin@example.com', 'admin123')

print("\n" + "="*60)
print("✅ SUPERUSER CREATED SUCCESSFULLY")
print("="*60)
print("\n📝 Admin Credentials:")
print("   Username: admin")
print("   Password: admin123")
print("   Email:    admin@example.com")
print("\n🔗 Access Admin Panel:")
print("   http://127.0.0.1:8000/admin/")
print("\n" + "="*60 + "\n")
