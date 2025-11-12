from django.db import models
import json


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField()
    
    # Biometric fields
    face_encoding = models.TextField(blank=True, null=True, help_text="Stored face encoding data")
    biometric_status = models.CharField(
        max_length=20, 
        choices=[
            ('NOT_ENROLLED', 'Not Enrolled'),
            ('ENROLLED', 'Enrolled'),
            ('FAILED', 'Enrollment Failed'),
        ],
        default='NOT_ENROLLED'
    )
    face_capture_date = models.DateTimeField(blank=True, null=True)
    fingerprint_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def name(self):
        """Convenience property used by templates: full name of student."""
        return f"{self.first_name} {self.last_name}"
    
    @property
    def is_biometric_enrolled(self):
        """Check if student has completed biometric enrollment."""
        return self.biometric_status == 'ENROLLED' and self.face_encoding


class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.BooleanField(default=False)  # True for present, False for absent

    class Meta:
        unique_together = ("student", "course", "date")

    def __str__(self):
        return f"{self.student} - {self.course} - {self.date} - {'Present' if self.status else 'Absent'}"