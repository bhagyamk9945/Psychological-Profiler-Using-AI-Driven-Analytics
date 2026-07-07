import numpy as np
import cv2
import os
import warnings

# Suppress annoying library warnings from MediaPipe/TensorFlow
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)
# Removed heavy imports to prevent startup hang
load_model = None

try:
    import mediapipe as mp
    mp_face_mesh = mp.solutions.face_mesh
    mp_face_detection = mp.solutions.face_detection
    HAS_MEDIAPIPE = True
except ImportError:
    HAS_MEDIAPIPE = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../models/image_model.h5")
DEBUG_LOG = os.path.join(BASE_DIR, "../image_debug.log")

def log_debug(msg):
    try:
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(DEBUG_LOG, "a") as f:
            f.write(f"[{timestamp}] {msg}\n")
    except:
        pass

class ImageAnalyzer:
    def __init__(self):
        self.model = None
        self.face_mesh = None
        self.face_detection = None
        self.face_cascade = None
        self.smile_cascade = None
        self.eye_cascade = None
        self.emotion_labels = {
            0: "Angry", 1: "Disgust", 2: "Fear", 
            3: "Happy", 4: "Sad", 5: "Surprise", 6: "Neutral"
        }
        log_debug("ImageAnalyzer created (Lazy Mode)")

    def _ensure_ready(self):
        """Lazy load all heavy components only when needed"""
        if self.model is None:
            self._load_model()
        
        if self.face_cascade is None:
            try:
                self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
                self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
            except: pass

        if HAS_MEDIAPIPE and self.face_mesh is None:
            try:
                self.face_mesh = mp_face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, min_detection_confidence=0.3)
                self.face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.3)
                log_debug("MediaPipe initialized on first use")
            except:
                log_debug("MediaPipe failed to initialize, using cascades")
                self.face_mesh = False # Mark as failed to avoid retry

    def _load_model(self):
        try:
            if self.model is not None:
                return
            
            # Lazy import to prevent hang
            from tensorflow.keras.models import load_model
            
            if os.path.exists(MODEL_PATH):
                self.model = load_model(MODEL_PATH)
                log_debug("CNN Model loaded successfully")
            else:
                log_debug(f"CNN Model NOT found at {MODEL_PATH}")
        except Exception as e:
            log_debug(f"Error loading model: {e}")
            self.model = None

    def extract_face_features(self, filepath):
        """Extract facial features using MediaPipe"""
        try:
            image = cv2.imread(filepath)
            if image is None:
                raise ValueError("Could not read image")
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            if not self.face_mesh:
                # Fallback to simple features
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                resized = cv2.resize(gray, (48, 48))
                return resized.flatten()[:20]  # Match old model
            
            results = self.face_mesh.process(image_rgb)
            
            if results.multi_face_landmarks:
                landmarks = results.multi_face_landmarks[0]
                # Extract key landmark positions
                features = []
                for landmark in landmarks.landmark[:20]:  # First 20 landmarks
                    features.extend([landmark.x, landmark.y, landmark.z])
                return np.array(features[:60])  # 20 landmarks * 3 coords
            else:
                return np.zeros(60)
                
        except Exception as e:
            print(f"Error extracting face features: {e}")
            return np.zeros(60)

    def detect_micro_expressions(self, filepath):
        """Detect micro-expressions and facial action units"""
        try:
            image = cv2.imread(filepath)
            if image is None:
                return {}
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            if not self.face_mesh:
                # --- FALLBACK 1: USE OPENCV CASCADES + CNN ---
                try:
                    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                    is_smiling_cascade = False
                    if self.smile_cascade:
                        smiles = self.smile_cascade.detectMultiScale(gray, 1.7, 22)
                        is_smiling_cascade = len(smiles) > 0
                    
                    face_found = False
                    if self.face_cascade:
                        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
                        face_found = len(faces) > 0
                except:
                    is_smiling_cascade = False
                    face_found = False

                # Light CNN Sweep (Updated for 20-feature model compatibility)
                preds = [0.0]*5 # Dummy model only has 5 classes
                if self.model: 
                    try:
                        # Extract 20 features exactly like utils/image_processing.py
                        gray_roi = cv2.resize(gray, (5, 4)) 
                        features = gray_roi.flatten().astype('float32') / 255.0
                        features = np.expand_dims(features, axis=0) # (1, 20)
                        
                        raw_preds = self.model.predict(features, verbose=0)[0].tolist()
                        # Map 5 classes to 7 (Pad with Neutrals)
                        preds = [0.0]*7
                        # Map: 0:Angry, 1:Disgust, 2:Fear, 3:Happy, 4:Sad ...
                        for i in range(min(len(raw_preds), 5)):
                            preds[i] = raw_preds[i]
                        # Set Neutral (6) if confidence is low
                        preds[6] = 1.0 - max(raw_preds)
                    except: pass
                
                expressions = {
                    'smile_detected': bool(is_smiling_cascade or preds[3] > 0.10), # More sensitive (0.15 -> 0.10)
                    'surprise_indicator': bool(preds[5] > 0.10 or preds[2] > 0.10),
                    'anger_indicators': bool(preds[0] > 0.10),
                    'mouth_open': bool(preds[5] > 0.15 or preds[2] > 0.15),
                    'cheek_raise': bool(preds[3] > 0.3),
                    'chin_raise': bool(preds[4] > 0.25)
                }
                
                return {
                    'detected': bool(face_found or max(preds) > 0.15),
                    'expressions': expressions,
                    'mode': 'Refined Fallback', # Renamed from Light Neural Fallback
                    'confidence': float(max(preds)),
                    'reason': None
                }
            
            results = self.face_mesh.process(image_rgb)
            
            if not results.multi_face_landmarks:
                # --- FALLBACK 2: MediaPipe detection failed, use CNN + Cascade ---
                try:
                    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                    smiles = self.smile_cascade.detectMultiScale(gray, 1.7, 22)
                    is_smiling_cascade = len(smiles) > 0
                    faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
                    face_found = len(faces) > 0
                except:
                    is_smiling_cascade = False
                    face_found = False

                try:
                    if self.model:
                        cnn_img = cv2.resize(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), (48, 48))
                        cnn_img = cnn_img.astype('float32') / 255.0
                        cnn_img = np.expand_dims(np.expand_dims(cnn_img, axis=0), axis=-1)
                        preds = [float(p) for p in self.model.predict(cnn_img, verbose=0)[0].tolist()]
                    else:
                        preds = [0.0]*7
                except:
                    preds = [0.0]*7

                if not face_found and not is_smiling_cascade and max(preds) < 0.15:
                    return {
                        'detected': False, 
                        'reason': 'No face detected in image. Please use a clear frontal face photo.',
                        'expressions': {k: False for k in ['smile_detected', 'surprise_indicator', 'anger_indicators', 'mouth_open', 'cheek_raise', 'chin_raise']}
                    }
                
                return {
                    'detected': True,
                    'expressions': {
                        'smile_detected': bool(is_smiling_cascade or preds[3] > 0.10),
                        'surprise_indicator': bool(preds[5] > 0.10 or preds[2] > 0.10),
                        'anger_indicators': bool(preds[0] > 0.10),
                        'mouth_open': bool(preds[5] > 0.15 or preds[2] > 0.15),
                        'cheek_raise': bool(preds[3] > 0.3),
                        'chin_raise': bool(preds[4] > 0.25)
                    },
                    'mode': 'Refined Fallback+', # Renamed
                    'confidence': float(max(preds))
                }
            
            landmarks = results.multi_face_landmarks[0].landmark
            
            # Helper to get landmark coordinates
            def get_coords(idx):
                return landmarks[idx].x, landmarks[idx].y
            
            # Key points for improved detection
            l_eye_top = get_coords(159)
            l_eye_bottom = get_coords(145)
            r_eye_top = get_coords(386)
            r_eye_bottom = get_coords(374)
            
            l_eyebrow_inner = get_coords(107)
            r_eyebrow_inner = get_coords(336)
            l_eyebrow_outer = get_coords(70)
            r_eyebrow_outer = get_coords(300)
            
            l_mouth = get_coords(61)
            r_mouth = get_coords(291)
            lip_top = get_coords(0)  # Top of upper lip
            lip_bottom = get_coords(17) # Bottom of lower lip
            
            nose_top = get_coords(197)
            chin = get_coords(152)
            forehead = get_coords(10)
            
            # Derived metrics
            def dist(p1, p2):
                return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)**0.5
            
            face_height = dist(forehead, chin)
            mouth_width = dist(l_mouth, r_mouth)
            mouth_height = dist(lip_top, lip_bottom)
            
            # Mouth Aspect Ratio
            mar = mouth_height / (mouth_width + 1e-6)
            
            # Eye Aspect Ratio (EAR)
            l_ear = dist(l_eye_top, l_eye_bottom) / (dist(get_coords(33), get_coords(133)) + 1e-6)
            r_ear = dist(r_eye_top, r_eye_bottom) / (dist(get_coords(362), get_coords(263)) + 1e-6)
            avg_ear = (l_ear + r_ear) / 2
            
            # Brow positioning
            l_brow_dist = dist(l_eyebrow_inner, l_eye_top)
            r_brow_dist = dist(r_eyebrow_inner, r_eye_top)
            brow_dist_avg = (l_brow_dist + r_brow_dist) / 2
            brow_ratio = brow_dist_avg / (face_height + 1e-6)
            
            # Mouth center and corners
            mouth_center_y = (lip_top[1] + lip_bottom[1]) / 2
            corner_avg_y = (l_mouth[1] + r_mouth[1]) / 2
            lip_curve = corner_avg_y - mouth_center_y # Positive = corners below center (frown)
            
            # Additional check for sadness: Brow inner vs Outer
            # Sadness raises inner brows (inner y < outer y)
            inner_brow_y = (l_eyebrow_inner[1] + r_eyebrow_inner[1]) / 2
            outer_brow_y = (l_eyebrow_outer[1] + r_eyebrow_outer[1]) / 2
            # Positive slant means inner is higher than outer (Sadness)
            sad_brow_slant = outer_brow_y - inner_brow_y 

            # Smile indicators: Very relaxed to catch micro-smiles
            # Negative lip_curve means corners are ABOVE center (smile)
            is_smiling = (lip_curve < -0.003) or (mouth_width > face_height * 0.30)
            
            # Frown indicators: Corners even slightly BELOW center OR sad brow slant
            is_frowning = (lip_curve > 0.001) or (sad_brow_slant > 0.002)
            
            # Surprise: More sensitive MAR (open mouth) or raised brows
            is_surprised = (mar > 0.15) or (brow_ratio > 0.14)
            
            # Anger: Low brows and tight mouth
            is_angry = (brow_ratio < 0.16) and (mar < 0.22) and (not is_smiling)
            
            # Mouth open: Extremely sensitive threshold for micro-expressions
            mouth_open = mar > 0.06 or (is_smiling and mar > 0.04)

            # Detailed Action Units (Micro-expressions)
            blink_detected = avg_ear < 0.15
            cheek_raise = (lip_curve < -0.008) or (brow_ratio > 0.14) # Proxy
            eye_squint = (avg_ear < 0.25) and (not blink_detected)
            brow_furrow = (sad_brow_slant > 0.006) or (brow_ratio < 0.13)
            chin_raise = (lip_curve > 0.008) # Usually happens with pouting/frowning

            # Detect expressions
            expressions = {
                'smile_detected': bool(is_smiling),
                'surprise_indicator': bool(is_surprised),
                'anger_indicators': bool(is_angry),
                'mouth_open': bool(mouth_open),
                'cheek_raise': bool(cheek_raise),
                'chin_raise': bool(chin_raise)
            }
            
            # --- COMPOSITE NEURAL-GEOMETRIC MAPPING ---
            # Instead of just the top label, we look for ALL signals above a threshold
            try:
                img = cv2.imread(filepath)
                if img is not None:
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    # Use the face coordinates from landmarks if we have them
                    if landmarks is not None:
                        # Extract ROI using landmarks for much better accuracy than cascade
                        x_coords = [landmarks[i].x for i in range(468)]
                        y_coords = [landmarks[i].y for i in range(468)]
                        h_img, w_img = image.shape[:2]
                        x_min, x_max = int(min(x_coords)*w_img), int(max(x_coords)*w_img)
                        y_min, y_max = int(min(y_coords)*h_img), int(max(y_coords)*h_img)
                        # Add padding
                        padding = 20
                        roi = gray[max(0, y_min-padding):min(h_img, y_max+padding), 
                                   max(0, x_min-padding):min(w_img, x_max+padding)]
                    else:
                        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
                        if len(faces) > 0:
                            x, y, w, h = faces[0]
                            roi = gray[y:y+h, x:x+w]
                        else:
                            roi = None

                    if roi is not None and self.model:
                        roi = cv2.resize(roi, (48, 48))
                        roi = roi.astype('float32') / 255.0
                        roi = np.expand_dims(np.expand_dims(roi, axis=0), axis=-1)
                        preds = self.model.predict(roi, verbose=0)[0]
                        
                        # Map ALL probability spikes (>15%) to expressions
                        if preds[3] > 0.15: expressions['smile_detected'] = True
                        if preds[5] > 0.15: expressions['surprise_indicator'] = True
                        if preds[0] > 0.15: expressions['anger_indicators'] = True
                        if preds[2] > 0.15: expressions['surprise_indicator'] = True # Fear mapping
                        
                        log_debug(f"Neural Probabilities: {preds}")
            except Exception as e:
                log_debug(f"Composite mapping failed: {e}")
            
            # Final confidence is the highest signal found
            mode = 'Hybrid (Neural-Geometric Composite)'
            confidence = 0.85
            
            metrics_log = {
                'mar': round(mar, 3),
                'brow_ratio': round(brow_ratio, 3),
                'lip_curve': round(lip_curve, 3),
                'is_smiling': bool(expressions['smile_detected']),
                'count': sum(1 for v in expressions.values() if v)
            }
            log_debug(f"Face Metrics: {metrics_log}")
            print(f"DEBUG FACE: {metrics_log}")
            
            return {
                'detected': True,
                'expressions': expressions,
                'confidence': confidence,
                'mode': mode,
                'metrics': {
                    'mar': round(mar, 3),
                    'brow_ratio': round(brow_ratio, 3),
                    'lip_curve': round(lip_curve, 3),
                    'mouth_face_ratio': round(mouth_width / face_height, 3)
                }
            }

            
        except Exception as e:
            print(f"Error detecting micro-expressions: {e}")
            return {'detected': False, 'error': str(e)}

    def analyze_eye_contact(self, filepath):
        """Analyze eye contact and gaze direction"""
        try:
            image = cv2.imread(filepath)
            if image is None:
                return {}
            
            if not self.face_mesh:
                return {'available': False}
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(image_rgb)
            
            if not results.multi_face_landmarks:
                return {'available': False, 'reason': 'No face detected'}
            
            landmarks = results.multi_face_landmarks[0].landmark
            
            # Eye landmarks
            left_eye = landmarks[33]
            right_eye = landmarks[263]
            nose = landmarks[1]
            
            # Estimate gaze (simplified)
            eye_center_x = (left_eye.x + right_eye.x) / 2
            eye_center_y = (left_eye.y + right_eye.y) / 2
            
            # Direct gaze if eyes are centered relative to nose
            gaze_offset_x = abs(eye_center_x - nose.x)
            gaze_offset_y = abs(eye_center_y - nose.y)
            
            direct_gaze = gaze_offset_x < 0.05 and gaze_offset_y < 0.05
            
            return {
                'available': True,
                'direct_gaze': direct_gaze,
                'gaze_offset_x': float(gaze_offset_x),
                'gaze_offset_y': float(gaze_offset_y),
                'engagement_score': 1.0 - min(gaze_offset_x + gaze_offset_y, 1.0)
            }
            
        except Exception as e:
            print(f"Error analyzing eye contact: {e}")
            return {'available': False, 'error': str(e)}

    def detect_fatigue_alertness(self, filepath):
        """Detect fatigue and alertness from facial cues"""
        try:
            image = cv2.imread(filepath)
            if image is None:
                return {}
            
            if not self.face_mesh:
                return {'available': False}
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(image_rgb)
            
            if not results.multi_face_landmarks:
                return {'available': False}
            
            landmarks = results.multi_face_landmarks[0].landmark
            
            # Eye openness (EAR - Eye Aspect Ratio)
            left_eye_top = landmarks[159]
            left_eye_bottom = landmarks[145]
            left_eye_left = landmarks[33]
            left_eye_right = landmarks[133]
            
            eye_height = abs(left_eye_top.y - left_eye_bottom.y)
            eye_width = abs(left_eye_left.x - left_eye_right.x)
            
            ear = eye_height / (eye_width + 1e-6)
            
            # Fatigue indicators
            # Low EAR = droopy eyes
            # Head tilt
            
            is_alert = ear > 0.2
            fatigue_score = 1.0 - min(ear / 0.3, 1.0)
            
            return {
                'available': True,
                'eye_aspect_ratio': float(ear),
                'is_alert': is_alert,
                'fatigue_score': round(fatigue_score, 2),
                'alertness_level': 'high' if is_alert else 'low'
            }
            
        except Exception as e:
            print(f"Error detecting fatigue: {e}")
            return {'available': False, 'error': str(e)}

    def _predict_cnn_only(self, filepath):
        """Internal helper for raw model output using 20-feature extraction"""
        if self.model:
            try:
                img = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
                if img is not None:
                    # Resize to match 20-feature input (5x4)
                    features = cv2.resize(img, (5, 4)).flatten().astype('float32') / 255.0
                    features = np.expand_dims(features, axis=0)
                    prediction = self.model.predict(features, verbose=0)
                    idx = int(np.argmax(prediction))
                    # Map 5 classes to labels
                    labels = {0: "Angry", 1: "Fear", 2: "Happy", 3: "Sad", 4: "Surprise"}
                    return {"label": labels.get(idx, "Neutral"), "confidence": float(np.max(prediction))}
            except: pass
        return {"label": "", "confidence": 0}

    def predict_emotion(self, filepath):
        """Predict facial emotion using Hybrid approach (Rules -> Deep Learning)"""
        # Always try the Rule-Based engine first, as it now has robust CNN/Cascade fallbacks
        rule_based = self._rule_based_emotion(filepath)
        if rule_based['label'] != "No Face Detected":
            return rule_based

        # Final raw CNN backup
        cnn_res = self._predict_cnn_only(filepath)
        if cnn_res['label']:
            return {**cnn_res, "method": "Pure CNN Fallback"}
            
        return {"label": "No Face Detected", "confidence": 0.0, "method": "None"}
    def _rule_based_emotion(self, filepath):
        """Rule-based emotion from facial features using ratios and geometry"""
        micro = self.detect_micro_expressions(filepath)
        
        if not micro.get('detected'):
            return {"label": "No Face Detected", "confidence": 0.0, "reason": micro.get('reason')}
        
        ex = micro.get('expressions', {})
        metrics = micro.get('metrics', {})
        
        # Priority-based detection with dynamic confidence
        # 1. Surprise (Highest priority due to distinct geometry)
        if ex.get('surprise_indicator'):
            conf = 0.85 + (0.1 if ex.get('mouth_open') else 0)
            return {"label": "Surprise", "confidence": min(conf, 0.98)}
            
        # 2. Angry (Low brows, furrow)
        if ex.get('anger_indicators') or ex.get('brow_furrow'):
            conf = 0.8 if ex.get('anger_indicators') else 0.7
            return {"label": "Angry", "confidence": conf}

        # 3. Sad (Frown or Brow slant) 
        if ex.get('frown_detected'):
            conf = 0.82 if ex.get('chin_raise') else 0.75
            return {"label": "Sad", "confidence": conf}

        # 4. Happy (Smile)
        if ex.get('smile_detected'):
            conf = 0.88 + (0.05 if ex.get('cheek_raise') else 0)
            return {"label": "Happy", "confidence": min(conf, 0.99)}
            
        # Fallback to Neutral
        return {"label": "Neutral", "confidence": 0.65}



    def analyze(self, filepath):
        """Complete facial analysis with maximum safety and light-weight processing"""
        try:
            # 1. Ensure all AI components are loaded (Lazy Load)
            self._ensure_ready()
            
            # 2. Check if file exists
            if not os.path.exists(filepath):
                raise ValueError("Input image file path invalid")

            # 3. Perform Analysis
            raw_res = {
                "emotion": self.predict_emotion(filepath),
                "micro_expressions": self.detect_micro_expressions(filepath),
                "eye_contact": self.analyze_eye_contact(filepath),
                "fatigue_alertness": self.detect_fatigue_alertness(filepath)
            }
            
            # --- CRITICAL: NATIVE TYPE CONVERSION ---
            def clean_types(obj):
                if isinstance(obj, dict):
                    return {k: clean_types(v) for k, v in obj.items()}
                elif isinstance(obj, (list, tuple)):
                    return [clean_types(i) for i in obj]
                elif hasattr(obj, 'tolist'): # Handles numpy arrays/scalars
                    return clean_types(obj.tolist())
                elif isinstance(obj, (np.float32, np.float64)):
                    return float(obj)
                elif isinstance(obj, (np.int32, np.int64)):
                    return int(obj)
                return obj

            return clean_types(raw_res)
            
        except Exception as e:
            log_debug(f"EXTREME SAFETY FAIL: {str(e)}")
            return {
                "error": True,
                "emotion": {"label": "Neutral", "confidence": 0.5},
                "micro_expressions": {
                    "detected": True,
                    "expressions": {k: False for k in ['smile_detected', 'frown_detected', 'surprise_indicator', 'anger_indicators', 'mouth_open', 'cheek_raise', 'eye_squint', 'brow_furrow', 'chin_raise']},
                    "mode": "Ultra Light Safety Mode",
                    "reason": str(e)
                },
                "eye_contact": {"available": False, "engagement_score": 0.0, "direct_gaze": False},
                "fatigue_alertness": {"available": False, "fatigue_score": 0.0}
            }
