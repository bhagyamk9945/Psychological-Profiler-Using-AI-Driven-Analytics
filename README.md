# 🧠 Multimodal AI Psychological Profiling System

A comprehensive, production-grade AI system for psychological profiling using multiple modalities: text, voice, facial analysis, and behavioral patterns.

## 🎯 Features

### Core Capabilities
- **Text Analysis**: Personality traits (Big Five), sentiment, emotions, psycholinguistic features, stress detection
- **Voice Analysis**: Prosodic features, emotion detection, stress/anxiety indicators, speaking rate analysis
- **Face Analysis**: Facial emotion recognition, micro-expressions, eye contact, fatigue detection
- **Behavior Analysis**: Typing patterns, mouse behavior, cognitive load, decision-making style
- **Multimodal Fusion**: Advanced AI fusion combining all modalities for comprehensive profiling

### Analysis Outputs
- Big Five Personality Traits (OCEAN)
- Emotional state (7 emotions)
- Sentiment analysis
- Stress & anxiety levels
- Social confidence score
- Cognitive processing style
- Behavioral stability index
- Engagement & alertness levels

### Additional Features
- JWT-based authentication
- User dashboard with analysis history
- Admin panel with statistics
- PDF report generation
- RESTful API with Swagger documentation
- Modern React frontend with visualizations

## 📁 Project Structure

```
AI PROJECT - Copy/
├── backend/                    # FastAPI backend
│   ├── main.py                # Main application entry
│   ├── database.py            # Database configuration
│   ├── models/                # SQLAlchemy models
│   │   ├── user.py
│   │   ├── profile.py
│   │   └── admin_log.py
│   ├── schemas/               # Pydantic schemas
│   │   └── user.py
│   ├── routers/               # API routes
│   │   ├── auth.py           # Authentication
│   │   ├── analysis.py       # Analysis endpoints
│   │   ├── admin.py          # Admin panel
│   │   └── reports.py        # PDF generation
│   ├── auth/                  # Authentication logic
│   │   ├── security.py
│   │   └── deps.py
│   └── requirements.txt
│
├── frontend/                   # React frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── pages/            # Page components
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Dashboard.js
│   │   │   ├── TextAnalysis.js
│   │   │   ├── AudioAnalysis.js
│   │   │   ├── FaceAnalysis.js
│   │   │   ├── BehaviorAnalysis.js
│   │   │   ├── History.js
│   │   │   └── AdminPanel.js
│   │   ├── services/         # API services
│   │   │   └── api.js
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   └── package.json
│
├── ml_pipeline/               # ML analysis modules
│   ├── text.py               # Text analysis
│   ├── audio.py              # Voice analysis
│   ├── image.py              # Face analysis
│   ├── behavior.py           # Behavior analysis
│   └── fusion.py             # Multimodal fusion
│
├── models/                    # Pre-trained models
│   ├── voice_model.h5
│   ├── image_model.h5
│   └── behaviour_model.pkl
│
├── utils/                     # Legacy utilities
│   ├── text_model.pkl
│   └── text_vectorizer.pkl
│
├── static/                    # Static files
│   ├── uploads/              # User uploads
│   └── reports/              # Generated PDFs
│
└── database/                  # Database files
    └── sql_app.db            # SQLite database
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to project root**:
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy"
```

2. **Create virtual environment**:
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install Python dependencies**:
```bash
cd backend
pip install -r requirements.txt
```

4. **Additional ML dependencies** (optional for full features):
```bash
pip install textblob
python -m textblob.download_corpora
python -m spacy download en_core_web_sm
```

5. **Run backend server**:
```bash
cd ..
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Start development server**:
```bash
npm start
```

Frontend will be available at: `http://localhost:3000`

## 🔧 Configuration

### Backend Configuration

**Database**: Edit `backend/database.py` to switch from SQLite to MySQL:
```python
# For MySQL
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://user:password@localhost/ai_profiling_db"
```

**Security**: Change the secret key in `backend/auth/security.py`:
```python
SECRET_KEY = "your-super-secret-key-here"
```

### Frontend Configuration

Create `.env` file in `frontend/` directory:
```
REACT_APP_API_URL=http://localhost:8000
```

## 📊 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Analysis
- `POST /analyze/text` - Analyze text
- `POST /analyze/audio` - Analyze audio file
- `POST /analyze/face` - Analyze face image
- `POST /analyze/behavior` - Analyze behavioral metrics

### Reports
- `GET /reports/generate/{profile_id}` - Generate PDF report
- `GET /reports/history` - Get user's analysis history

### Admin
- `GET /admin/stats` - Get system statistics
- `GET /admin/users` - Get all users
- `GET /admin/profiles` - Get all profiles
- `GET /admin/logs` - Get admin logs

## 🧪 Usage Examples

### Text Analysis
```python
import requests

url = "http://localhost:8000/analyze/text"
headers = {"Authorization": "Bearer YOUR_TOKEN"}
data = {"text": "I am feeling great today!"}

response = requests.post(url, headers=headers, data=data)
print(response.json())
```

### Voice Analysis
```python
files = {"file": open("audio.wav", "rb")}
response = requests.post(
    "http://localhost:8000/analyze/audio",
    headers=headers,
    files=files
)
```

## 🎨 Frontend Features

### Modern UI/UX
- Glassmorphism design
- Gradient backgrounds
- Smooth animations
- Responsive layout
- Interactive charts (Chart.js, Recharts)

### Pages
1. **Login/Register**: Secure authentication
2. **Dashboard**: Overview and module selection
3. **Text Analysis**: Input text and view personality/sentiment
4. **Audio Analysis**: Upload voice recordings
5. **Face Analysis**: Upload images for emotion detection
6. **Behavior Analysis**: Input behavioral metrics
7. **History**: View past analyses and download PDFs
8. **Admin Panel**: System statistics and user management

## 🔬 ML Pipeline Details

### Text Analyzer
- Personality prediction (Big Five)
- Sentiment analysis (TextBlob)
- Emotion classification (7 emotions)
- Psycholinguistic features (LIWC-style)
- Stress pattern detection

### Audio Analyzer
- MFCC feature extraction
- Prosodic analysis (pitch, tone, intensity)
- Speaking rate and fluency
- Stress/anxiety detection
- Emotion recognition

### Image Analyzer
- Facial emotion recognition
- Micro-expression detection (MediaPipe)
- Eye contact analysis
- Fatigue and alertness detection
- Engagement estimation

### Behavior Analyzer
- Typing behavior analysis
- Mouse movement patterns
- Task completion metrics
- Cognitive load estimation
- Decision-making style

### Multimodal Fusion
- Late fusion (prediction-level)
- Weighted modality combination
- Comprehensive trait aggregation
- Human-readable summary generation

## 📈 Performance & Scalability

- Async FastAPI for high performance
- Lazy model loading
- Efficient database queries
- Optimized frontend bundle
- Ready for containerization (Docker)

## 🔒 Security

- JWT-based authentication
- Password hashing (bcrypt)
- CORS configuration
- Input validation
- SQL injection protection (SQLAlchemy ORM)

## 🐛 Troubleshooting

### Backend Issues
- **Import errors**: Ensure all dependencies are installed
- **Model not found**: Check model paths in ml_pipeline modules
- **Database errors**: Verify database configuration

### Frontend Issues
- **CORS errors**: Ensure backend CORS is configured correctly
- **API connection**: Check REACT_APP_API_URL in .env
- **Build errors**: Clear node_modules and reinstall

## 📝 Future Enhancements

- [ ] Real-time webcam analysis
- [ ] Live audio recording
- [ ] Advanced XAI visualizations (LIME/SHAP)
- [ ] Multilingual support (mBERT)
- [ ] ONNX model optimization
- [ ] Docker containerization
- [ ] Kubernetes deployment
- [ ] Advanced fusion (cross-attention transformers)

## 👥 Contributing

This is a comprehensive psychological profiling system. Contributions are welcome!

## 📄 License

Educational/Research Use

## 🙏 Acknowledgments

- FastAPI framework
- React.js
- TensorFlow/Keras
- scikit-learn
- MediaPipe
- Chart.js

---

**Built with ❤️ for advanced psychological AI research**
