"""
Simplified Face Recognition and Biometric Authentication Module
Uses OpenCV Haar Cascades for face detection and histogram-based matching.
For production with better accuracy, install: face-recognition (requires Visual C++)
"""

import cv2
import numpy as np
import json
import logging
import base64
from typing import Optional, Tuple, List

logger = logging.getLogger(__name__)

# Load pre-trained face detection classifier
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)


class FaceRecognitionEngine:
    """
    Simplified face recognition using OpenCV Haar Cascades.
    - Detects face regions using cascade classifier
    - Creates histograms of detected faces
    - Compares histograms for matching
    """
    
    RECOGNITION_TOLERANCE = 0.3  # Histogram similarity threshold
    
    @staticmethod
    def encode_face_from_image(image_data: bytes) -> Optional[dict]:
        """
        Detect and encode a face from image data.
        
        Args:
            image_data: Image file bytes
            
        Returns:
            Dict with face info or None if no face found
        """
        try:
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                logger.error("Failed to decode image")
                return None
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                logger.warning("No face detected in image")
                return None
            
            if len(faces) > 1:
                logger.warning(f"Multiple faces detected ({len(faces)}), using first one")
            
            # Extract face region
            x, y, w, h = faces[0]
            face_roi = gray[y:y+h, x:x+w]
            
            # Create histogram
            hist = cv2.calcHist([face_roi], [0], None, [256], [0, 256])
            hist = cv2.normalize(hist, hist).flatten()
            
            return {
                'histogram': hist.tolist(),
                'width': int(w),
                'height': int(h),
                'x': int(x),
                'y': int(y)
            }
        
        except Exception as e:
            logger.error(f"Error encoding face: {str(e)}")
            return None
    
    @staticmethod
    def encode_face_from_base64(base64_string: str) -> Optional[dict]:
        """Extract and encode a face from base64 encoded image string."""
        try:
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            image_data = base64.b64decode(base64_string)
            return FaceRecognitionEngine.encode_face_from_image(image_data)
        
        except Exception as e:
            logger.error(f"Error decoding base64 face: {str(e)}")
            return None
    
    @staticmethod
    def verify_face(test_encoding: dict, stored_encoding_json: str) -> Tuple[bool, float]:
        """
        Verify if a test face matches a stored face encoding.
        
        Args:
            test_encoding: Face encoding dict to test
            stored_encoding_json: Stored face encoding as JSON string
            
        Returns:
            Tuple of (is_match: bool, similarity: float)
        """
        try:
            stored_dict = json.loads(stored_encoding_json)
            stored_hist = np.array(stored_dict['histogram'], dtype=np.float32)
            test_hist = np.array(test_encoding['histogram'], dtype=np.float32)
            
            # Reshape for cv2.compareHist
            stored_hist = stored_hist.reshape(-1, 1)
            test_hist = test_hist.reshape(-1, 1)
            
            # Compare histograms using correlation
            similarity = cv2.compareHist(stored_hist, test_hist, cv2.HISTCMP_CORREL)
            
            is_match = similarity > FaceRecognitionEngine.RECOGNITION_TOLERANCE
            
            return is_match, float(similarity)
        
        except Exception as e:
            logger.error(f"Error verifying face: {str(e)}")
            return False, 0.0
    
    @staticmethod
    def identify_student(test_encoding: dict, students_with_encodings: List) -> Optional[Tuple]:
        """
        Identify a student by comparing face against multiple stored encodings.
        
        Args:
            test_encoding: Face encoding dict to test
            students_with_encodings: List of (student, encoding_json) tuples
            
        Returns:
            Tuple of (student, similarity) or None if no match
        """
        try:
            if not students_with_encodings:
                return None
            
            test_hist = np.array(test_encoding['histogram'], dtype=np.float32).reshape(-1, 1)
            best_student = None
            best_similarity = 0
            
            for student, encoding_json in students_with_encodings:
                try:
                    stored_dict = json.loads(encoding_json)
                    stored_hist = np.array(stored_dict['histogram'], dtype=np.float32).reshape(-1, 1)
                    
                    similarity = cv2.compareHist(stored_hist, test_hist, cv2.HISTCMP_CORREL)
                    
                    if similarity > best_similarity:
                        best_similarity = similarity
                        best_student = student
                
                except Exception as e:
                    logger.debug(f"Error comparing with student: {str(e)}")
                    continue
            
            if best_student and best_similarity > FaceRecognitionEngine.RECOGNITION_TOLERANCE:
                return best_student, best_similarity
            
            return None
        
        except Exception as e:
            logger.error(f"Error identifying student: {str(e)}")
            return None
    
    @staticmethod
    def encoding_to_json(encoding: dict) -> str:
        """Convert encoding dict to JSON string."""
        return json.dumps(encoding, default=str)
    
    @staticmethod
    def draw_face_box(image_data: bytes, label: str = "Face Detected") -> Optional[bytes]:
        """Draw bounding box around detected face."""
        try:
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                return None
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(img, label, (x, y-10), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            _, buffer = cv2.imencode('.jpg', img)
            return buffer.tobytes()
        
        except Exception as e:
            logger.error(f"Error drawing face box: {str(e)}")
            return None


class BiometricEnrollmentValidator:
    """Validates and processes biometric enrollment data."""
    
    MIN_IMAGE_SIZE = (200, 200)
    MAX_IMAGE_SIZE = (4000, 4000)
    ALLOWED_FORMATS = ['jpeg', 'jpg', 'png']
    
    @staticmethod
    def validate_image(image_data: bytes) -> Tuple[bool, str]:
        """
        Validate image format and size.
        
        Returns:
            Tuple of (is_valid: bool, message: str)
        """
        try:
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                return False, "Invalid image format"
            
            height, width = img.shape[:2]
            
            if (width, height) < BiometricEnrollmentValidator.MIN_IMAGE_SIZE:
                return False, f"Image too small. Minimum {BiometricEnrollmentValidator.MIN_IMAGE_SIZE[0]}x{BiometricEnrollmentValidator.MIN_IMAGE_SIZE[1]}"
            
            if (width, height) > BiometricEnrollmentValidator.MAX_IMAGE_SIZE:
                return False, f"Image too large. Maximum {BiometricEnrollmentValidator.MAX_IMAGE_SIZE[0]}x{BiometricEnrollmentValidator.MAX_IMAGE_SIZE[1]}"
            
            return True, "Valid image"
        
        except Exception as e:
            return False, f"Image validation error: {str(e)}"
    
    @staticmethod
    def validate_face_quality(image_data: bytes) -> Tuple[bool, str]:
        """
        Validate face quality and clarity.
        
        Returns:
            Tuple of (is_valid: bool, message: str)
        """
        try:
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                return False, "Cannot read image"
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Check if face exists
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return False, "No face detected in image. Please upload a clear photo of your face."
            
            # Calculate Laplacian variance (measure of focus/blur)
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            if laplacian_var < 100:
                return False, "Image is too blurry. Please use a clearer photo"
            
            return True, "Image quality is good"
        
        except Exception as e:
            return False, f"Quality check error: {str(e)}"
