# Multimodal AI Psychological Profiling System - Setup Guide

## Quick Start (Windows)

### Option 1: Automated Setup
Simply double-click `start_app.bat` - it will:
- Create virtual environment
- Install all dependencies
- Start backend server (port 8000)
- Start frontend server (port 3000)

### Option 2: Manual Setup

#### Backend
```cmd
python -m venv venv
venv\Scripts\activate
cd backend
pip install -r requirements.txt
cd ..
uvicorn backend.main:app --reload
```

#### Frontend
```cmd
cd frontend
npm install
npm start
```

## Quick Start (Linux/Mac)

```bash
chmod +x start_app.sh
./start_app.sh
```

## First Time Setup

### 1. Install Prerequisites
- Python 3.8+ ([python.org](https://python.org))
- Node.js 16+ ([nodejs.org](https://nodejs.org))

### 2. Clone/Download Project
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy"
```

### 3. Backend Setup
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Optional: Install additional NLP models
pip install textblob
python -m textblob.download_corpora
python -m spacy download en_core_web_sm
```

### 4. Frontend Setup
```bash
cd frontend
npm install
```

### 5. Database Initialization
The database will be created automatically on first run. For MySQL:

1. Create database:
```sql
CREATE DATABASE ai_profiling_db;
```

2. Update `backend/database.py`:
```python
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://user:password@localhost/ai_profiling_db"
```

## Running the Application

### Development Mode

**Backend** (Terminal 1):
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend** (Terminal 2):
```bash
cd frontend
npm start
```

### Access Points
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

## Default Credentials

No default users exist. Register a new account at:
http://localhost:3000/register

## Testing the System

### 1. Register Account
- Go to http://localhost:3000/register
- Create account with name, email, password

### 2. Login
- Login with your credentials
- You'll be redirected to dashboard

### 3. Try Text Analysis
- Click "Text Analysis"
- Enter sample text: "I am feeling very happy and excited about this amazing project!"
- Click "Analyze Text"
- View personality traits, sentiment, emotions

### 4. Try Other Modules
- **Audio**: Upload .wav file
- **Face**: Upload face image (.jpg, .png)
- **Behavior**: Enter typing speed, error rate, mouse speed

### 5. View History
- Click "History" to see past analyses
- Download PDF reports

### 6. Admin Panel
- Click "Admin" to view statistics
- See all users and profiles

## Troubleshooting

### Backend Won't Start
**Error**: `ModuleNotFoundError`
**Solution**: 
```bash
pip install -r backend/requirements.txt
```

**Error**: `Port 8000 already in use`
**Solution**:
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Frontend Won't Start
**Error**: `npm: command not found`
**Solution**: Install Node.js from nodejs.org

**Error**: `Port 3000 already in use`
**Solution**: Kill process or use different port:
```bash
PORT=3001 npm start
```

### API Connection Issues
**Error**: `Network Error` or `CORS Error`
**Solution**: 
1. Ensure backend is running on port 8000
2. Check `frontend/.env`:
```
REACT_APP_API_URL=http://localhost:8000
```

### Model Not Found Warnings
These are normal if you haven't trained custom models. The system will use rule-based fallbacks.

To use custom models, place them in:
- `models/voice_model.h5`
- `models/image_model.h5`
- `models/behaviour_model.pkl`
- `utils/text_model.pkl`
- `utils/text_vectorizer.pkl`

## Production Deployment

### Backend (FastAPI)
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend (React)
```bash
cd frontend
npm run build

# Serve with static server
npm install -g serve
serve -s build -p 3000
```

### Using Docker (Optional)

Create `Dockerfile` in backend/:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t ai-profiling-backend .
docker run -p 8000:8000 ai-profiling-backend
```

## Environment Variables

### Backend
Create `backend/.env`:
```
DATABASE_URL=sqlite:///./sql_app.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend
Create `frontend/.env`:
```
REACT_APP_API_URL=http://localhost:8000
```

## Database Migration (MySQL)

1. Install MySQL client:
```bash
pip install pymysql
```

2. Create database:
```sql
CREATE DATABASE ai_profiling_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

3. Update connection string in `backend/database.py`

4. Run application - tables will be created automatically

## Support

For issues or questions:
1. Check this setup guide
2. Review README.md
3. Check API documentation at /docs
4. Review error logs in terminal

## Next Steps

After successful setup:
1. ✅ Explore all analysis modules
2. ✅ Test with different inputs
3. ✅ Generate PDF reports
4. ✅ Review admin panel
5. ✅ Customize for your needs

---

**Happy Profiling! 🧠**
