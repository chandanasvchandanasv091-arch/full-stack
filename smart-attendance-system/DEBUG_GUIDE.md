# Enrollment System - Debug Guide

## Common Issues and Solutions

---

## 1. "Please select or capture a face image first" Error

**Cause**: Image was not properly selected or captured.

**Solutions**:
- Drag and drop image to upload area
- Click on upload area to select file
- Use camera capture and wait for it to complete
- Check that file is JPG/PNG format

**Debug Steps**:
```javascript
// Open browser console (F12) and type:
console.log("Current image data:", currentImageData);
console.log("Student ID:", CURRENT_STUDENT_ID);
```

---

## 2. "Error: Student ID not found" or "undefined" Error

**Cause**: Django context not passing user_id to template.

**Solutions**:

1. **Check Django View**:
```python
# In views.py, make sure user_id is in context
context = {
    'student': student,
    'user_id': user_id,  # This line MUST exist
}
```

2. **Check Template**:
```html
<!-- Near top of <script> tag -->
const CURRENT_STUDENT_ID = {{ user_id }};  <!-- Should NOT be "undefined" -->
```

3. **Check Browser Console**:
```javascript
// F12 > Console tab
console.log("CURRENT_STUDENT_ID:", CURRENT_STUDENT_ID);
```

---

## 3. API Returns 404 Error

**Cause**: Student ID is incorrect or student doesn't exist.

**Solutions**:

1. **Verify Student Exists**:
```bash
# In terminal
cd backend
py -3 manage.py shell

# Then in shell:
from attendanceApp.models import Student
Student.objects.all().values('id', 'first_name', 'last_name', 'biometric_status')
```

2. **Check API Endpoint**:
```javascript
// Browser console
console.log("API endpoint:", `/api/students/${CURRENT_STUDENT_ID}/enroll_face/`);
```

3. **Test with curl**:
```bash
# In terminal, replace 1 with actual student ID
curl -X POST http://localhost:8000/api/students/1/enroll_face/ \
  -F "face_image=@test.jpg" -v
```

---

## 4. "No face detected in image" Error

**Cause**: OpenCV Haar Cascade couldn't find a face in the image.

**Reasons**:
- Face too small
- Face at angle/profile view
- Multiple faces in image
- Poor lighting
- Face partially obscured

**Solutions**:
- Use clear, front-facing photo
- Ensure face is at least 1/4 of image size
- Good lighting (natural or well-lit indoor)
- Remove glasses, hats, or masks
- Take photo alone, not in group

**Debug Steps**:
```python
# In Django shell
from attendanceApp.biometrics import BiometricEnrollmentValidator, FaceRecognitionEngine
import cv2

# Read your test image
with open('/path/to/image.jpg', 'rb') as f:
    image_data = f.read()

# Check if face is detected
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)
import numpy as np
nparr = np.frombuffer(image_data, np.uint8)
img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(gray, 1.3, 5)
print(f"Faces found: {len(faces)}")
if len(faces) > 0:
    print(f"Face dimensions: {faces[0]}")
```

---

## 5. "Image is too blurry" Error

**Cause**: Image quality check failed (Laplacian variance < 100).

**Solutions**:
- Use steadier hand when taking photo
- Ensure good lighting
- Use faster camera settings if available
- Take multiple photos and pick clearest one
- Use tripod if available

**Debug Steps**:
```python
# Check image clarity
from attendanceApp.biometrics import BiometricEnrollmentValidator
import cv2
import numpy as np

with open('/path/to/image.jpg', 'rb') as f:
    image_data = f.read()

nparr = np.frombuffer(image_data, np.uint8)
img = cv2.imdecode(nparr, cv2.COLOR_BGR2GRAY)
laplacian_var = cv2.Laplacian(img, cv2.CV_64F).var()
print(f"Laplacian variance: {laplacian_var}")
print(f"Threshold: 100")
print(f"Clear enough: {laplacian_var > 100}")
```

---

## 6. Camera Permission Denied

**Cause**: Browser doesn't have permission to access camera.

**Solutions**:

**Chrome/Edge**:
1. Click 🔒 icon in address bar
2. Find "Camera" permission
3. Change to "Allow"
4. Reload page

**Firefox**:
1. Type `about:preferences#privacy` in address bar
2. Find "Permissions" section
3. Click "Settings" next to Camera
4. Add `http://localhost:8000` and set to "Allow"

**Safari**:
1. System Preferences → Security & Privacy
2. Grant camera permission for Safari

---

## 7. Camera Feed Shows Black Screen

**Cause**: Camera is busy or not initialized properly.

**Solutions**:
1. Close other camera apps (video calls, zoom, etc.)
2. Reload page and try again
3. Check if camera works in other apps first
4. Try different browser
5. Restart computer

**Debug Steps**:
```javascript
// Browser console
navigator.mediaDevices.enumerateDevices()
  .then(devices => console.log(devices))
  .catch(err => console.error(err));
```

---

## 8. Enrollment Progress Bar Stuck

**Cause**: API request taking too long or failed silently.

**Solutions**:

1. **Check Network Tab**:
   - Open F12 → Network tab
   - Click "Enroll My Face"
   - Look for request to `/api/students/*/enroll_face/`
   - Check response status and body

2. **Check Server Logs**:
```bash
# In terminal where Django is running
# Look for ERROR messages
```

3. **Test API Directly**:
```bash
curl -X POST http://localhost:8000/api/students/1/enroll_face/ \
  -F "face_image=@test.jpg" -v
```

---

## 9. "Enrollment already in progress" Message

**Cause**: Two enrollment requests sent simultaneously.

**Solution**:
- Wait for first enrollment to complete (watch progress bar)
- Don't click button multiple times
- Wait at least 3-5 seconds between enrollments

---

## 10. Database Shows Face Encoding as Empty

**Cause**: Encoding failed silently or wasn't saved.

**Solutions**:

1. **Check Database**:
```bash
cd backend
py -3 manage.py shell

from attendanceApp.models import Student
s = Student.objects.get(id=1)
print(f"Status: {s.biometric_status}")
print(f"Encoding: {s.face_encoding[:100]}...")
print(f"Capture date: {s.face_capture_date}")
```

2. **Try Enrollment Again**:
- Use different, clearer photo
- Use camera capture instead of upload
- Check browser console for errors

3. **Check File Permissions**:
```bash
# Ensure database is writable
ls -la backend/db.sqlite3
```

---

## Complete Debug Checklist

```
Frontend (Browser):
☐ Browser console shows no errors (F12)
☐ CURRENT_STUDENT_ID is not "undefined"
☐ Image data is captured (currentImageData is set)
☐ Network requests succeed (Network tab shows 200 status)

Backend (Django):
☐ Django server is running
☐ No errors in terminal/console
☐ Student record exists in database
☐ api.py imports are correct

System:
☐ opencv-python installed (py -3 -c "import cv2")
☐ numpy installed (py -3 -c "import numpy")
☐ Camera is accessible
☐ Camera permissions granted

Image:
☐ Image is JPG or PNG format
☐ Image has clear face
☐ Face is front-facing
☐ Face is at least 200x200 pixels
☐ Image is well-lit
☐ Image is not blurry
```

---

## Detailed API Response Examples

### Successful Enrollment

```json
{
  "success": true,
  "message": "Face enrollment successful for John Doe",
  "student": {
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "enrollment_date": "2025-11-01",
    "biometric_status": "ENROLLED",
    "face_capture_date": "2025-11-12T12:00:00Z",
    "is_biometric_enrolled": true
  }
}
```

### Failed Enrollment - No Face

```json
{
  "error": "No face detected in image. Please upload a clear photo of your face."
}
```

### Failed Enrollment - Image Too Small

```json
{
  "error": "Image too small. Minimum 200x200"
}
```

### Failed Enrollment - Image Too Blurry

```json
{
  "error": "Image is too blurry. Please use a clearer photo"
}
```

### Failed Enrollment - Missing Image Field

```json
{
  "error": "face_image field is required"
}
```

---

## Performance Profiling

### Check Face Detection Speed

```python
import time
from attendanceApp.biometrics import FaceRecognitionEngine

with open('/path/to/image.jpg', 'rb') as f:
    image_data = f.read()

# Measure encoding time
start = time.time()
encoding = FaceRecognitionEngine.encode_face_from_image(image_data)
elapsed = time.time() - start

print(f"Face encoding time: {elapsed:.3f} seconds")
print(f"Is reasonable: {elapsed < 5}")  # Should be < 5 seconds
```

### Check Matching Speed

```python
import time
from attendanceApp.biometrics import FaceRecognitionEngine
import json

# Assume you have 10 enrolled students
test_encoding = {...}  # Some test encoding
enrolled_encodings = [...]  # List of enrolled face encodings

start = time.time()
result = FaceRecognitionEngine.identify_student(test_encoding, enrolled_encodings)
elapsed = time.time() - start

print(f"Identification time: {elapsed:.3f} seconds")
print(f"Is reasonable: {elapsed < 2}")  # Should be < 2 seconds
```

---

## Getting Help

1. **Check Django Logs**: Look at terminal where server is running
2. **Enable Debug Logs**: Add `import logging; logging.basicConfig(level=logging.DEBUG)` to api.py
3. **Use Django Shell**: `py -3 manage.py shell` to test code
4. **Check Database**: Use `py -3 manage.py dbshell` to query database
5. **API Testing**: Use PostMan, Insomnia, or curl to test endpoints directly

---

**Last Updated**: November 12, 2025
