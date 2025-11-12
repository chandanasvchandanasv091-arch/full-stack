from django.urls import path, include
from . import views
from rest_framework import routers
from .api import StudentViewSet, CourseViewSet, AttendanceViewSet

router = routers.DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'attendance', AttendanceViewSet)

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('reports/', views.reports, name='reports'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
    path('face-recognition/', views.face_recognition, name='face_recognition'),
    path('api/', include(router.urls)),
]
