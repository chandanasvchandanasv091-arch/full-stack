# Face Recognition Enrollment & Testing Guide

## System Status
✅ **Server Running**: http://localhost:8000/
✅ **Face Recognition Enabled**: OpenCV-based face detection and histogram matching
✅ **All Dependencies Installed**: opencv-python, numpy
✅ **Django REST Framework Configured**

---

## Testing the Enrollment System

### Step 1: Create a Test Student Account

If you don't have a student account yet, create one:

```bash
cd backend
py -3 manage.py shell
```

Then run:

```python
from attendanceApp.models import Student
from datetime import date

# Create a test student
student = Student.objects.create(
    first_name="John",
    last_name="Doe",
    email="john@example.com",
    enrollment_date=date.today(),
    biometric_status='NOT_ENROLLED'
)
print(f"Student created with ID: {student.id}")
```

### Step 2: Log In to the System

1. Go to: http://localhost:8000/login/
2. Use credentials:
   - **Username**: `admin`
   - **Password**: `admin123`
3. Click "Log In"

### Step 3: Access Face Recognition Page

1. After login, you should see a dashboard
2. Click on **🔐 Face Recognition** in the navigation menu
3. Or go directly to: http://localhost:8000/face-recognition/

### Step 4: Enroll Your Face

**Option A: Upload a Photo**

1. Click on the **Upload Face Photo** section
2. Upload a clear photo of your face (JPG or PNG format)
3. Photo should be:
   - ✅ Clear and well-lit
   - ✅ Face directly facing camera
   - ✅ At least 200x200 pixels
4. Click **Enroll My Face** button
5. Wait for enrollment to complete (progress bar shows steps)

**Option B: Use Live Camera**

1. Click on **Live Camera Enrollment** section
2. Click **Start Camera** button
3. Allow camera permissions when prompted
4. Position your face in the camera view
5. Click **Capture Photo** to take snapshot
6. Click **Enroll My Face** button

### Step 5: Verify Enrollment

1. Go to http://localhost:8000/admin/
2. Login with admin credentials
3. Click on **Students**
4. Find your student record
5. Check that:
   - ✅ `biometric_status` = "ENROLLED"
   - ✅ `face_capture_date` is set to current date/time
   - ✅ `face_encoding` contains histogram data

---

## Troubleshooting

### Issue: "undefined" Error on Page Load

**Solution**: 
- Clear browser cache (Ctrl+Shift+Delete)
- Hard refresh page (Ctrl+Shift+R)
- Check browser console for JavaScript errors

### Issue: "No face detected in image"

**Solution**:
- Ensure your face is clearly visible
- Make sure face is not too small (minimum 200x200 pixels)
- Try in better lighting
- Use a straight-on photo, not at an angle
- Remove sunglasses or masks if wearing

### Issue: Camera Permission Denied

**Solution**:
- Check browser camera permissions
- Go to Settings → Privacy → Camera
- Allow camera access for localhost
- Try a different browser if issue persists

### Issue: Camera Feed Shows Black Screen

**Solution**:
- Check if another application is using the camera
- Close video chat apps or other camera-using apps
- Restart browser
- Try restarting the computer

### Issue: Enrollment Says "Face Quality Too Blurry"

**Solution**:
- Use a clearer, well-lit photo
- Make sure there's no motion blur
- Use a phone camera or good quality webcam
- Try in better lighting conditions

---

## Face Recognition Matching Details

### How It Works

1. **Enrollment Phase**:
   - Upload photo → Detect face using OpenCV Haar Cascades
   - Create histogram of detected face region
   - Store histogram data in database

2. **Verification Phase**:
   - Upload test photo → Detect face
   - Compare test histogram with stored histograms
   - Calculate similarity score (0-100%)
   - **Match if similarity > 30%**

3. **Attendance Marking**:
   - Verified student ID is confirmed
   - Select course from dropdown
   - Mark attendance in database

### Accuracy Notes

- **Threshold**: 30% similarity = match found
- **Lighting**: Works best in consistent lighting
- **Face Position**: Front-facing is most accurate
- **Resolution**: Higher resolution images = better matching

---

## API Endpoints for Testing

### Enroll Face
```
POST /api/students/{student_id}/enroll_face/
Content-Type: multipart/form-data

Body:
  face_image: <image_file>
```

**Success Response (200)**:
```json
{
    "success": true,
    "message": "Face enrollment successful for John Doe",
    "student": {
        "id": 1,
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "biometric_status": "ENROLLED",
        "face_capture_date": "2025-11-12T12:00:00Z"
    }
}
```

### Verify Face
```
POST /api/students/verify_face/
Content-Type: multipart/form-data

Body:
  face_image: <image_file>
```

**Match Response (200)**:
```json
{
    "matched": true,
    "student": {
        "id": 1,
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com"
    },
    "confidence": 65.5,
    "distance": 0.345
}
```

**No Match Response (200)**:
```json
{
    "matched": false,
    "message": "No matching student found. Please make sure your face is clearly visible.",
    "confidence": 0
}
```

### Mark Attendance
```
POST /api/students/{student_id}/mark_attendance_biometric/
Content-Type: application/json

Body:
{
    "course_id": 1
}
```

**Success Response (200)**:
```json
{
    "success": true,
    "message": "Attendance marked for John Doe in Introduction to Python",
    "attendance": {
        "id": 5,
        "student": 1,
        "course": 1,
        "date": "2025-11-12",
        "status": true
    }
}
```

---

## Testing with cURL (Command Line)

### 1. Upload Photo for Enrollment
```bash
curl -X POST http://localhost:8000/api/students/1/enroll_face/ \
  -F "face_image=@/path/to/photo.jpg"
```

### 2. Verify Face
```bash
curl -X POST http://localhost:8000/api/students/verify_face/ \
  -F "face_image=@/path/to/test_photo.jpg"
```

### 3. Mark Attendance
```bash
curl -X POST http://localhost:8000/api/students/1/mark_attendance_biometric/ \
  -H "Content-Type: application/json" \
  -d '{"course_id": 1}'
```

---

## System Architecture

```
┌─────────────────────────────────────────────┐
│         Web Browser (Face Recognition)      │
│    http://localhost:8000/face-recognition   │
└────────────────────┬────────────────────────┘
                     │
                     │ HTTP POST (Multipart)
                     ▼
┌─────────────────────────────────────────────┐
│       Django REST API Endpoints             │
│  /api/students/{id}/enroll_face/            │
│  /api/students/verify_face/                 │
│  /api/students/{id}/mark_attendance/        │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│    Biometrics Module (biometrics.py)        │
│  - FaceRecognitionEngine                    │
│  - BiometricEnrollmentValidator             │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│    OpenCV Face Detection & Matching         │
│  - Haar Cascade Classifier (Detection)      │
│  - Histogram Matching (Verification)        │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│    SQLite Database (db.sqlite3)             │
│  - Student (face_encoding, status)          │
│  - Attendance (student, course, date)       │
└─────────────────────────────────────────────┘
```

---

## Next Steps

1. ✅ Enroll at least 3 test students
2. ✅ Test verification with each student's face
3. ✅ Test attendance marking
4. ✅ Check database records in admin panel
5. ✅ View attendance reports

---

## Performance Tips

1. **Faster Enrollment**: Use 300x300 pixel image minimum
2. **Better Matching**: Consistent lighting when enrolling and verifying
3. **Higher Accuracy**: Front-facing photos, neutral background
4. **Bulk Testing**: Use API endpoints for automated testing

---

## Support

For issues or questions:
1. Check browser console (F12) for errors
2. Check Django logs in terminal
3. Verify OpenCV is installed: `py -3 -c "import cv2; print(cv2.__version__)"`
4. Verify numpy is installed: `py -3 -c "import numpy; print(numpy.__version__)"`

---

**Last Updated**: November 12, 2025
**System Version**: 1.0
**Face Recognition Engine**: OpenCV + Histogram Matching
