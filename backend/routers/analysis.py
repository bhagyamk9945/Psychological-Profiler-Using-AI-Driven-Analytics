from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.user import User
from ..models.profile import Profile
from ..auth.deps import get_current_user
# Make sure the project root is on PYTHONPATH so `ml_pipeline` can be imported
import sys
import os
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


import shutil
import json

router = APIRouter(prefix="/analyze", tags=["Analysis"])

# Lazily initialized analyzers
_analyzers = {
    'text': None,
    'audio': None,
    'image': None,
    'behavior': None,
    'fusion': None
}

def get_analyzer(name):
    # Import analyzers lazily so FastAPI startup doesn't crash if ML/model deps are missing.
    # FORCE RELOAD for image analyzer to pick up recent code fixes
    if name == 'image':
        import importlib
        import ml_pipeline.image
        importlib.reload(ml_pipeline.image)
        _analyzers[name] = ml_pipeline.image.ImageAnalyzer()
        return _analyzers[name]

    if _analyzers[name] is None:
        print(f"Initializing {name} analyzer (this may take a few seconds)...")
        from ml_pipeline import TextAnalyzer, AudioAnalyzer, ImageAnalyzer, BehaviorAnalyzer, MultimodalFusion

        if name == 'text':
            _analyzers[name] = TextAnalyzer()
        elif name == 'audio':
            _analyzers[name] = AudioAnalyzer()
        elif name == 'image':
            _analyzers[name] = ImageAnalyzer()
        elif name == 'behavior':
            _analyzers[name] = BehaviorAnalyzer()
        elif name == 'fusion':
            _analyzers[name] = MultimodalFusion()
    return _analyzers[name]

# Use absolute path so uploads work regardless of working directory
_ROUTER_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(os.path.dirname(_ROUTER_DIR))
UPLOAD_DIR = os.path.join(_PROJECT_ROOT, "static", "uploads")
# Create upload directory if it doesn't exist
try:
    if os.path.isfile(UPLOAD_DIR):
        os.remove(UPLOAD_DIR)
    os.makedirs(UPLOAD_DIR, exist_ok=True)
except Exception as e:
    print(f"Warning: Could not create upload directory: {e}")

@router.post("/text")
def analyze_text(
    text: str = Form(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        analyzer = get_analyzer('text')
        results = analyzer.analyze(text)
        
        new_profile = Profile(
            user_id=current_user.id,
            text_content=text,
            personality_scores=results.get('personality', {}),
            sentiment=results.get('sentiment', {}).get('label', 'Neutral'),
            emotions=results.get('emotions', {}), 
            behavior_metrics={},
            stress_level=float(results.get('stress_analysis', {}).get('stress_score', 0.0))
        )
        db.add(new_profile)
        db.commit()
        
        return results
    except Exception as e:
        print(f"Error in text analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/audio")
def analyze_audio(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        file_location = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        analyzer = get_analyzer('audio')
        results = analyzer.analyze(file_location)
        
        new_profile = Profile(
            user_id=current_user.id,
            audio_path=file_location,
            emotions=results.get('emotion', {}),
            personality_scores={},
            behavior_metrics={},
            stress_level=float(results.get('stress_anxiety', {}).get('stress_score', 0.0))
        )
        db.add(new_profile)
        db.commit()
        
        results['version'] = "1.1-fixed"
        return results
    except Exception as e:
        print(f"Error in audio analysis: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/face")
def analyze_face(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        file_location = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        analyzer = get_analyzer('image')
        results = analyzer.analyze(file_location)
        
        new_profile = Profile(
            user_id=current_user.id,
            image_path=file_location,
            emotions=results.get('emotion', {}),
            personality_scores={},
            behavior_metrics={},
            stress_level=float(results.get('fatigue_alertness', {}).get('fatigue_score', 0.0))
        )
        db.add(new_profile)
        db.commit()
        
        return results
    except Exception as e:
        # This catch block is for unexpected errors *outside* of the analyzer's internal handling
        error_msg = f"Analysis crash in FastAPI endpoint: {str(e)}"
        print(f"ERROR: {error_msg}")
        import traceback
        traceback.print_exc()
        # Return a 200 with error info so the UI can explain what happened
        # instead of a generic red box
        return {
            "error": True,
            "detail": error_msg,
            "emotion": {"label": "Error during analysis", "confidence": 0, "method": "None"},
            "micro_expressions": {"detected": False, "reason": str(e), "expressions": {}},
            "eye_contact": {"available": False, "engagement_score": 0.0, "direct_gaze": False},
            "fatigue_alertness": {"available": False, "fatigue_score": 0.0}
        }

@router.post("/behavior")
def analyze_behavior(
    typing_speed: float = Form(...),
    error_rate: float = Form(...),
    mouse_speed: float = Form(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        analyzer = get_analyzer('behavior')
        results = analyzer.analyze(typing_speed, error_rate, mouse_speed)
        
        new_profile = Profile(
            user_id=current_user.id,
            behavior_metrics={
                "typing_speed": typing_speed,
                "error_rate": error_rate,
                "mouse_speed": mouse_speed,
                "analysis": results
            },
            personality_scores={},
            emotions={},
            stress_level=float(results.get('detailed_analysis', {}).get('aggregated_traits', {}).get('anxiety', 0.0))
        )
        db.add(new_profile)
        db.commit()
        
        return results
    except Exception as e:
        print(f"Error in behavior analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/fusion")
def get_multimodal_fusion(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Fetch latest analysis for each modality
    text_prof = db.query(Profile).filter(Profile.user_id == current_user.id, Profile.text_content != None).order_by(Profile.created_at.desc()).first()
    audio_prof = db.query(Profile).filter(Profile.user_id == current_user.id, Profile.audio_path != None).order_by(Profile.created_at.desc()).first()
    face_prof = db.query(Profile).filter(Profile.user_id == current_user.id, Profile.image_path != None).order_by(Profile.created_at.desc()).first()
    
    # Structure results for fusion
    text_res = {
        "personality": text_prof.personality_scores, 
        "sentiment": {"label": text_prof.sentiment}, 
        "emotions": text_prof.emotions, 
        "stress_analysis": {"stress_score": text_prof.stress_level}
    } if text_prof else None
    
    audio_res = {
        "emotion": audio_prof.emotions, 
        "stress_anxiety": {"stress_score": audio_prof.stress_level},
        "speaking_analysis": {"fluency_score": 0.8} # Mock for now
    } if audio_prof else None
    
    face_res = {
        "emotion": face_prof.emotions, 
        "fatigue_alertness": {"fatigue_score": face_prof.stress_level, "available": True},
        "eye_contact": {"available": True, "engagement_score": 0.8, "direct_gaze": True}
    } if face_prof else None
    
    # Perform fusion
    engine = get_analyzer('fusion')
    fused_results = engine.fuse(text_res, audio_res, face_res, None)
    
    return fused_results

