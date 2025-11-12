from django.core.management.base import BaseCommand
from attendanceApp.models import Student, Course, Attendance
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Seed the database with sample students, courses and attendance records'

    def handle(self, *args, **options):
        # Create courses
        course_python, _ = Course.objects.get_or_create(code='CS101', defaults={'name': 'Introduction to Programming', 'description': 'Basic programming concepts'})
        course_math, _ = Course.objects.get_or_create(code='MATH01', defaults={'name': 'Calculus I', 'description': 'Introductory calculus'})

        # Create students
        students = []
        students_data = [
            ('Alice', 'Johnson', 'alice@example.com'),
            ('Bob', 'Smith', 'bob@example.com'),
            ('Carol', 'Nguyen', 'carol@example.com'),
        ]
        for first, last, email in students_data:
            student, created = Student.objects.get_or_create(email=email, defaults={'first_name': first, 'last_name': last, 'enrollment_date': date.today() - timedelta(days=30)})
            students.append(student)

        # Create attendance for last 5 days
        for i in range(5):
            d = date.today() - timedelta(days=i)
            for student in students:
                Attendance.objects.get_or_create(student=student, course=course_python, date=d, defaults={'status': True})
                Attendance.objects.get_or_create(student=student, course=course_math, date=d, defaults={'status': False})

        self.stdout.write(self.style.SUCCESS('Seeded sample courses, students and attendance records.'))
