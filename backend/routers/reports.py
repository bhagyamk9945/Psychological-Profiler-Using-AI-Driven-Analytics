from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from ..database import get_db
from ..auth.deps import get_current_user
from ..models.user import User
from ..models.profile import Profile
import os
import json
from datetime import datetime

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/generate/{profile_id}")
def generate_pdf_report(
    profile_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.id == profile_id, Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    # Create PDF (lazy import so server startup doesn't require reportlab)
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        from reportlab.lib.units import inch
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"reportlab is required to generate PDF reports: {e}")

    os.makedirs("static/reports", exist_ok=True)
    filename = f"static/reports/profile_{profile_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    
    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1*inch, height - 1*inch, "Psychological Profile Report")
    
    # User info
    c.setFont("Helvetica", 12)
    c.drawString(1*inch, height - 1.5*inch, f"User: {current_user.name}")

    created_at = profile.created_at
    if hasattr(created_at, "strftime"):
        created_at_str = created_at.strftime('%Y-%m-%d %H:%M')
    else:
        created_at_str = str(created_at) if created_at is not None else "N/A"
    c.drawString(1*inch, height - 1.7*inch, f"Date: {created_at_str}")

    # Personality Scores
    y_pos = height - 2.2*inch

    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y_pos, "Big Five Personality Traits:")
    
    if profile.personality_scores:
        y_pos -= 0.3*inch
        c.setFont("Helvetica", 11)
        for trait, score in profile.personality_scores.items():
            c.drawString(1.2*inch, y_pos, f"{trait}: {score}")
            y_pos -= 0.2*inch
    
    # Emotions
    y_pos -= 0.3*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y_pos, "Emotional Analysis:")
    
    if profile.emotions:
        y_pos -= 0.3*inch
        c.setFont("Helvetica", 11)
        c.drawString(1.2*inch, y_pos, f"Detected: {json.dumps(profile.emotions)}")
    
    # Sentiment
    y_pos -= 0.5*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y_pos, f"Sentiment: {profile.sentiment or 'N/A'}")
    
    # Stress Level
    y_pos -= 0.3*inch
    c.drawString(1*inch, y_pos, f"Stress Level: {profile.stress_level or 0.0}")
    
    # Summary
    y_pos -= 0.5*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y_pos, "AI-Generated Summary:")
    
    y_pos -= 0.3*inch
    c.setFont("Helvetica", 10)
    summary = generate_summary(profile)
    
    # Wrap text
    max_width = 6.5 * inch
    lines = []
    words = summary.split()
    current_line = ""
    for word in words:
        test_line = current_line + " " + word if current_line else word
        if c.stringWidth(test_line, "Helvetica", 10) < max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)

    # Pagination-ish safety: avoid writing past bottom margin.
    bottom_margin = 1.0 * inch
    line_height = 0.2 * inch
    for line in lines:
        if y_pos - line_height < bottom_margin:
            c.showPage()
            y_pos = height - 1.0 * inch
            c.setFont("Helvetica", 10)
        c.drawString(1.2*inch, y_pos, line)
        y_pos -= line_height

    
    c.save()
    
    return FileResponse(filename, media_type='application/pdf', filename=f"profile_report_{profile_id}.pdf")

def generate_summary(profile: Profile) -> str:
    """Generate human-readable summary from profile data"""
    parts = []
    
    if profile.personality_scores:
        # Find dominant traits
        scores = profile.personality_scores
        high_traits = [k for k, v in scores.items() if v > 0.6]
        if high_traits:
            parts.append(f"You show high levels of {', '.join(high_traits).lower()}")
    
    if profile.sentiment:
        parts.append(f"with a {profile.sentiment.lower()} emotional tone")
    
    if profile.stress_level and profile.stress_level > 0.5:
        parts.append("and elevated stress indicators")
    elif profile.stress_level:
        parts.append("and low stress levels")
    
    if profile.emotions:
        emotion_label = profile.emotions.get('label') or profile.emotions.get('dominant', '')
        if emotion_label:
            parts.append(f"Primary emotion detected: {emotion_label}")
    
    if parts:
        return ". ".join(parts) + "."
    else:
        return "Insufficient data for comprehensive analysis."

@router.get("/history")
def get_user_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profiles = db.query(Profile).filter(Profile.user_id == current_user.id).order_by(Profile.created_at.desc()).all()
    return profiles

@router.delete("/{profile_id}")
def delete_profile(
    profile_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.id == profile_id, Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    # Optional: Delete physical files if they exist
    if profile.audio_path and os.path.exists(profile.audio_path):
        try:
            os.remove(profile.audio_path)
        except Exception as e:
            print(f"Error removing audio file: {e}")
            
    if profile.image_path and os.path.exists(profile.image_path):
        try:
            os.remove(profile.image_path)
        except Exception as e:
            print(f"Error removing image file: {e}")

    db.delete(profile)
    db.commit()
    return {"message": "Analysis deleted successfully"}
