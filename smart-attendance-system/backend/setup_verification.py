"""
Smart Attendance System - Face Recognition Setup Verification Script

This script verifies that all components are properly installed and configured
for the face recognition biometric system.

Usage:
    python setup_verification.py
"""

import sys
import os

def print_header(text):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def check_import(package_name, import_name=None):
    """Check if a package is installed."""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✅ {package_name}")
        return True
    except ImportError:
        print(f"❌ {package_name} - NOT INSTALLED")
        return False

def check_file_exists(filepath):
    """Check if a file exists."""
    if os.path.exists(filepath):
        print(f"✅ {filepath}")
        return True
    else:
        print(f"❌ {filepath} - NOT FOUND")
        return False

def check_django_apps():
    """Check Django apps and configurations."""
    print("\n📋 Checking Django Configuration...")
    
    try:
        import django
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartAttendance.settings')
        django.setup()
        
        from django.apps import apps
        from attendanceApp.models import Student, Course, Attendance
        
        print("✅ Django configured properly")
        print("✅ Student model accessible")
        print("✅ Course model accessible")
        print("✅ Attendance model accessible")
        
        # Check biometric fields
        student_fields = [f.name for f in Student._meta.get_fields()]
        biometric_fields = ['face_encoding', 'biometric_status', 'face_capture_date']
        
        all_present = all(field in student_fields for field in biometric_fields)
        
        if all_present:
            print("✅ Biometric fields added to Student model")
            return True
        else:
            print("❌ Biometric fields missing from Student model")
            print("   Run: python manage.py migrate")
            return False
            
    except Exception as e:
        print(f"❌ Django setup error: {str(e)}")
        return False

def main():
    """Run all verification checks."""
    print_header("🔐 Face Recognition System - Setup Verification")
    
    all_good = True
    
    # Check Python version
    print("📌 Python Version Check")
    if sys.version_info >= (3, 8):
        print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    else:
        print(f"❌ Python 3.8+ required (found {sys.version_info.major}.{sys.version_info.minor})")
        all_good = False
    
    # Check required packages
    print_header("📦 Required Packages")
    packages = [
        ('Django', 'django'),
        ('Django REST Framework', 'rest_framework'),
        ('Pillow', 'PIL'),
        ('NumPy', 'numpy'),
        ('OpenCV', 'cv2'),
        ('face-recognition', 'face_recognition'),
    ]
    
    for package_name, import_name in packages:
        if not check_import(package_name, import_name):
            all_good = False
    
    # Check project files
    print_header("📁 Project Files")
    files_to_check = [
        'attendanceApp/models.py',
        'attendanceApp/api.py',
        'attendanceApp/views.py',
        'attendanceApp/biometrics.py',
        'attendanceApp/templates/face_recognition.html',
        'attendanceApp/migrations/0002_biometric_fields.py',
        'db.sqlite3',
        'requirements.txt',
    ]
    
    for filepath in files_to_check:
        full_path = os.path.join(os.path.dirname(__file__), 'backend', filepath)
        if not check_file_exists(filepath):
            all_good = False
    
    # Check Django configuration
    print_header("⚙️  Django Configuration")
    if not check_django_apps():
        all_good = False
    
    # Summary
    print_header("📋 Verification Summary")
    
    if all_good:
        print("✅ All checks passed! Face recognition system is ready to use.")
        print("\n🚀 Next steps:")
        print("   1. Start the server: python manage.py runserver")
        print("   2. Open browser: http://localhost:8000/face-recognition/")
        print("   3. Enroll your face and test the system")
        print("\n📖 Documentation: See BIOMETRIC_SYSTEM.md for detailed guide")
        return 0
    else:
        print("⚠️  Some checks failed. Please fix issues above.")
        print("\n🔧 Common solutions:")
        print("   - Install missing packages: pip install -r requirements.txt")
        print("   - Run migrations: python manage.py migrate")
        print("   - Check file paths and permissions")
        print("\n💬 Need help? Check DEVELOPMENT_GUIDE.md")
        return 1

if __name__ == '__main__':
    sys.exit(main())
