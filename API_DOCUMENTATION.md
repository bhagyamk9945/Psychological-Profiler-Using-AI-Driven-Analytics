# API Documentation - Multimodal AI Psychological Profiling System

## Base URL
```
http://localhost:8000
```

## Authentication

All protected endpoints require JWT token in Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## 🔐 Authentication Endpoints

### Register User
**POST** `/auth/register`

Register a new user account.

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com"
}
```

**Error Responses:**
- `400 Bad Request` - Email already registered

---

### Login
**POST** `/auth/login`

Login and receive JWT access token.

**Request Body:** (form-data)
```
username: john@example.com  (use email as username)
password: securepassword123
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid credentials

---

## 📝 Text Analysis

### Analyze Text
**POST** `/analyze/text`

Analyze text for personality, sentiment, emotions, and stress patterns.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:** (form-data)
```
text: "I am feeling great today! This project is amazing and I'm excited to work on it."
```

**Response:** `200 OK`
```json
{
  "personality": {
    "Openness": 0.65,
    "Conscientiousness": 0.55,
    "Extraversion": 0.72,
    "Agreeableness": 0.68,
    "Neuroticism": 0.23
  },
  "sentiment": {
    "polarity": 0.85,
    "subjectivity": 0.65,
    "label": "Positive"
  },
  "emotions": {
    "scores": {
      "joy": 0.45,
      "sadness": 0.05,
      "anger": 0.02,
      "fear": 0.03,
      "surprise": 0.15,
      "disgust": 0.01
    },
    "dominant": "joy",
    "confidence": 0.45
  },
  "psycholinguistic": {
    "first_person_pronouns": 0.15,
    "second_person_pronouns": 0.0,
    "third_person_pronouns": 0.0,
    "cognitive_processing": 0.08,
    "social_orientation": 0.05,
    "analytical_thinking": 0.12,
    "word_count": 15,
    "avg_word_length": 4.5
  },
  "stress_analysis": {
    "stress_score": 0.15,
    "risk_level": "low",
    "stress_indicators_found": 0,
    "requires_attention": false
  }
}
```

---

## 🎤 Audio Analysis

### Analyze Audio
**POST** `/analyze/audio`

Analyze audio file for voice emotion, prosodic features, and stress.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:** (multipart/form-data)
```
file: <audio_file.wav>
```

**Supported Formats:** WAV, MP3, OGG

**Response:** `200 OK`
```json
{
  "emotion": {
    "label": "happy",
    "confidence": 0.78
  },
  "prosodic_features": {
    "avg_pitch": 185.5,
    "pitch_variation": 45.2,
    "intensity": 0.065,
    "zero_crossing_rate": 0.082,
    "spectral_centroid": 2150.3,
    "spectral_rolloff": 4200.8
  },
  "speaking_analysis": {
    "duration_seconds": 5.2,
    "speaking_rate": 4.5,
    "pause_ratio": 0.15,
    "fluency_score": 0.85
  },
  "stress_anxiety": {
    "stress_score": 0.25,
    "stress_level": "low",
    "anxiety_indicators": {
      "voice_tremor": false,
      "rapid_speech": false,
      "hesitation": false
    }
  }
}
```

---

## 😊 Face Analysis

### Analyze Face
**POST** `/analyze/face`

Analyze facial image for emotions, micro-expressions, and engagement.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:** (multipart/form-data)
```
file: <face_image.jpg>
```

**Supported Formats:** JPG, PNG, BMP

**Response:** `200 OK`
```json
{
  "emotion": {
    "label": "Happy",
    "confidence": 0.82
  },
  "micro_expressions": {
    "detected": true,
    "expressions": {
      "smile_detected": true,
      "frown_detected": false,
      "raised_eyebrows": false,
      "surprise_indicator": false
    },
    "confidence": 0.7
  },
  "eye_contact": {
    "available": true,
    "direct_gaze": true,
    "gaze_offset_x": 0.02,
    "gaze_offset_y": 0.015,
    "engagement_score": 0.88
  },
  "fatigue_alertness": {
    "available": true,
    "eye_aspect_ratio": 0.28,
    "is_alert": true,
    "fatigue_score": 0.15,
    "alertness_level": "high"
  }
}
```

---

## ⌨️ Behavior Analysis

### Analyze Behavior
**POST** `/analyze/behavior`

Analyze typing and mouse behavior for psychological traits.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:** (form-data)
```
typing_speed: 65.5
error_rate: 4.2
mouse_speed: 520.0
```

**Response:** `200 OK`
```json
{
  "behavior_prediction": {
    "trait_index": 2,
    "status": "success"
  },
  "detailed_analysis": {
    "aggregated_traits": {
      "confidence": 0.72,
      "anxiety": 0.18,
      "focus": 0.68,
      "impulsiveness": 0.12,
      "cognitive_load": 0.25,
      "attentiveness": 0.75,
      "self_control": 0.70,
      "decision_style": "balanced",
      "behavioral_stability": 0.78
    },
    "typing_analysis": {
      "traits": {
        "confidence": 0.72,
        "anxiety": 0.18,
        "cognitive_load": 0.25,
        "focus": 0.68,
        "impulsiveness": 0.12
      },
      "metrics": {
        "typing_speed_wpm": 65.5,
        "error_rate_percent": 4.2,
        "dwell_time_ms": 0,
        "flight_time_ms": 0
      }
    },
    "mouse_analysis": {
      "traits": {
        "attentiveness": 0.75,
        "impulsiveness": 0.15,
        "stress": 0.22,
        "self_control": 0.70
      },
      "metrics": {
        "mouse_speed": 520.0,
        "click_accuracy": 0.8,
        "idle_time_percent": 0.0,
        "movement_smoothness": 0.5
      }
    }
  }
}
```

---

## 📊 Reports

### Generate PDF Report
**GET** `/reports/generate/{profile_id}`

Generate and download PDF report for a specific analysis.

**Headers:**
```
Authorization: Bearer <token>
```

**Parameters:**
- `profile_id` (path) - ID of the profile to generate report for

**Response:** `200 OK`
- Content-Type: `application/pdf`
- Downloads PDF file

---

### Get Analysis History
**GET** `/reports/history`

Get user's analysis history.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "user_id": 1,
    "text_content": "Sample text...",
    "audio_path": null,
    "image_path": null,
    "personality_scores": {...},
    "emotions": {...},
    "sentiment": "Positive",
    "stress_level": 0.15,
    "behavior_metrics": {},
    "created_at": "2025-12-09T21:30:00"
  }
]
```

---

## 👨‍💼 Admin Endpoints

### Get Statistics
**GET** `/admin/stats`

Get system statistics (admin only).

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "total_users": 15,
  "total_profiles": 142,
  "recent_analyses": 10
}
```

---

### Get All Users
**GET** `/admin/users`

Get list of all users (admin only).

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-12-01T10:00:00"
  }
]
```

---

### Get All Profiles
**GET** `/admin/profiles`

Get all analysis profiles (admin only).

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "user_id": 1,
    "created_at": "2025-12-09T21:30:00",
    ...
  }
]
```

---

### Get Admin Logs
**GET** `/admin/logs`

Get admin action logs.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "admin_id": 1,
    "action": "Viewed stats",
    "timestamp": "2025-12-09T21:35:00"
  }
]
```

---

## Error Responses

### Standard Error Format
```json
{
  "detail": "Error message here"
}
```

### Common Status Codes
- `200 OK` - Success
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Missing or invalid token
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## Rate Limiting

Currently no rate limiting implemented. For production, consider:
- 100 requests per minute per user
- 1000 requests per hour per IP

---

## Data Privacy

- All user data is stored securely
- Passwords are hashed using bcrypt
- JWT tokens expire after 30 minutes
- User data is isolated per account
- Admin access is logged

---

## Testing with cURL

### Register
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"test123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -F "username=test@example.com" \
  -F "password=test123"
```

### Analyze Text
```bash
curl -X POST http://localhost:8000/analyze/text \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "text=I am feeling great today!"
```

---

## Testing with Python

```python
import requests

# Login
response = requests.post(
    "http://localhost:8000/auth/login",
    data={"username": "test@example.com", "password": "test123"}
)
token = response.json()["access_token"]

# Analyze text
headers = {"Authorization": f"Bearer {token}"}
data = {"text": "I am feeling great!"}
response = requests.post(
    "http://localhost:8000/analyze/text",
    headers=headers,
    data=data
)
print(response.json())
```

---

## Interactive Documentation

Visit these URLs when the server is running:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

**For more information, see README.md and SETUP_GUIDE.md**
