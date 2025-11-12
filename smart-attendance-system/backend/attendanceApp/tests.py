from django.test import TestCase
from .models import Student, Attendance, Course

class StudentModelTest(TestCase):
    def setUp(self):
        self.student = Student.objects.create(name="John Doe", roll_number="12345")

    def test_student_creation(self):
        self.assertEqual(self.student.name, "John Doe")
        self.assertEqual(self.student.roll_number, "12345")

class AttendanceModelTest(TestCase):
    def setUp(self):
        self.course = Course.objects.create(name="Mathematics")
        self.student = Student.objects.create(name="Jane Doe", roll_number="54321")
        self.attendance = Attendance.objects.create(student=self.student, course=self.course, date="2023-10-01", status="Present")

    def test_attendance_creation(self):
        self.assertEqual(self.attendance.student, self.student)
        self.assertEqual(self.attendance.course, self.course)
        self.assertEqual(self.attendance.status, "Present")

    def test_attendance_date(self):
        self.assertEqual(str(self.attendance.date), "2023-10-01")