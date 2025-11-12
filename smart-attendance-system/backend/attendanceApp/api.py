from rest_framework import serializers, viewsets, status
from rest_framework.decorators import action, permission_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from django.shortcuts import get_object_or_404
from .models import Student, Course, Attendance
from .biometrics import FaceRecognitionEngine, BiometricEnrollmentValidator
import logging

logger = logging.getLogger(__name__)


class StudentSerializer(serializers.ModelSerializer):
    is_biometric_enrolled = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'enrollment_date', 
                  'biometric_status', 'face_capture_date', 'is_biometric_enrolled']


class StudentBiometricSerializer(serializers.ModelSerializer):
    """Serializer for biometric enrollment."""
    face_image = serializers.ImageField(write_only=True, required=True)
    
    class Meta:
        model = Student
        fields = ['id', 'face_image', 'biometric_status']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'code', 'description']


class AttendanceSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all(), source='student', write_only=True)
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all(), source='course', write_only=True)

    class Meta:
        model = Attendance
        fields = ['id', 'student', 'student_id', 'course', 'course_id', 'date', 'status']


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    parser_classes = (MultiPartParser, FormParser)
    
    @action(detail=True, methods=['post'], parser_classes=(MultiPartParser, FormParser), permission_classes=[IsAuthenticated])
    def enroll_face(self, request, pk=None):
        """
        Enroll a student's face for biometric recognition.
        POST /api/students/{id}/enroll_face/
        """
        student = self.get_object()
        
        # Check if face_image is provided
        if 'face_image' not in request.FILES:
            return Response(
                {'error': 'face_image field is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        face_image = request.FILES['face_image']
        
        try:
            # Read image data
            image_data = face_image.read()
            
            # Validate image
            is_valid, message = BiometricEnrollmentValidator.validate_image(image_data)
            if not is_valid:
                return Response(
                    {'error': message},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Validate face quality
            is_valid, message = BiometricEnrollmentValidator.validate_face_quality(image_data)
            if not is_valid:
                return Response(
                    {'error': message},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Encode face
            face_encoding = FaceRecognitionEngine.encode_face_from_image(image_data)
            
            if face_encoding is None:
                return Response(
                    {'error': 'No face detected in image. Please upload a clear photo of your face.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Save encoding to student
            student.face_encoding = FaceRecognitionEngine.encoding_to_json(face_encoding)
            student.biometric_status = 'ENROLLED'
            student.face_capture_date = timezone.now()
            student.save()
            
            logger.info(f"Student {student.id} - {student.name} enrolled successfully")
            
            return Response({
                'success': True,
                'message': f'Face enrollment successful for {student.name}',
                'student': StudentSerializer(student).data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            logger.error(f"Face enrollment error for student {pk}: {str(e)}")
            student.biometric_status = 'FAILED'
            student.save()
            
            return Response(
                {'error': f'Enrollment failed: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'], parser_classes=(MultiPartParser, FormParser), permission_classes=[IsAuthenticated])
    def verify_face(self, request):
        """
        Verify and identify student by face.
        POST /api/students/verify_face/
        """
        if 'face_image' not in request.FILES:
            return Response(
                {'error': 'face_image field is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        face_image = request.FILES['face_image']
        
        try:
            # Read and encode test face
            image_data = face_image.read()
            test_encoding = FaceRecognitionEngine.encode_face_from_image(image_data)
            
            if test_encoding is None:
                return Response(
                    {'error': 'No face detected in the provided image'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Get all enrolled students
            enrolled_students = Student.objects.filter(
                biometric_status='ENROLLED',
                face_encoding__isnull=False
            ).exclude(face_encoding='')
            
            if not enrolled_students.exists():
                return Response(
                    {'error': 'No enrolled students found'},
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Prepare encodings list
            students_with_encodings = [
                (student, student.face_encoding)
                for student in enrolled_students
            ]
            
            # Identify student
            result = FaceRecognitionEngine.identify_student(test_encoding, students_with_encodings)
            
            if result is None:
                return Response({
                    'matched': False,
                    'message': 'No matching student found. Please make sure your face is clearly visible.',
                    'confidence': 0
                }, status=status.HTTP_200_OK)
            
            student, distance = result
            confidence = max(0, (1 - distance) * 100)
            
            logger.info(f"Student {student.id} - {student.name} verified with confidence {confidence:.2f}%")
            
            return Response({
                'matched': True,
                'student': StudentSerializer(student).data,
                'confidence': round(confidence, 2),
                'distance': round(float(distance), 4)
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            logger.error(f"Face verification error: {str(e)}")
            return Response(
                {'error': f'Verification failed: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def mark_attendance_biometric(self, request, pk=None):
        """
        Mark attendance for a student using their verified face.
        POST /api/students/{id}/mark_attendance_biometric/
        """
        student = self.get_object()
        course_id = request.data.get('course_id')
        
        if not course_id:
            return Response(
                {'error': 'course_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            course = Course.objects.get(id=course_id)
            
            # Create or update attendance
            attendance, created = Attendance.objects.get_or_create(
                student=student,
                course=course,
                date=timezone.now().date(),
                defaults={'status': True}
            )
            
            if not created:
                attendance.status = True
                attendance.save()
            
            return Response({
                'success': True,
                'message': f'Attendance marked for {student.name} in {course.name}',
                'attendance': AttendanceSerializer(attendance).data
            }, status=status.HTTP_200_OK)
        
        except Course.DoesNotExist:
            return Response(
                {'error': 'Course not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(f"Error marking attendance: {str(e)}")
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('student', 'course').all().order_by('-date')
    serializer_class = AttendanceSerializer
