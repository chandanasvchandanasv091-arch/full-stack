from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from datetime import datetime
from .models import Attendance, Student, Course
from .forms import AttendanceForm


def dashboard(request):
    total_students = Student.objects.count()
    total_classes = Course.objects.count()
    total_attendance = Attendance.objects.count()
    enrolled_students = Student.objects.filter(biometric_status='ENROLLED').count()
    context = {
        'total_students': total_students,
        'total_classes': total_classes,
        'total_attendance': total_attendance,
        'enrolled_students': enrolled_students,
        'current_year': datetime.now().year,
    }
    return render(request, 'dashboard.html', context)


def attendance_list(request):
    attendance_records = Attendance.objects.select_related('student', 'course').all().order_by('-date')
    context = {
        'attendance_records': attendance_records,
    }
    return render(request, 'attendance_list.html', context)


@login_required
def mark_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'mark_attendance.html', {'form': form})


@login_required
def face_recognition(request):
    """
    Face recognition enrollment and attendance marking page.
    Allows students to enroll their face and mark attendance using face recognition.
    """
    user_id = request.user.id if request.user.is_authenticated else None
    
    # Try to get student for current user
    student = None
    if user_id:
        try:
            student = Student.objects.get(id=user_id)
        except Student.DoesNotExist:
            pass
    
    context = {
        'student': student,
        'user_id': user_id,
    }
    return render(request, 'face_recognition.html', context)


def reports(request):
    attendance_records = Attendance.objects.select_related('student', 'course').all().order_by('student', 'date')
    context = {
        'attendance_records': attendance_records,
    }
    return render(request, 'reports.html', context)
