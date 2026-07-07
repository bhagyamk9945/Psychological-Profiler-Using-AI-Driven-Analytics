from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.user import User
from ..models.admin_log import AdminLog
from ..models.profile import Profile
from ..auth.admin_deps import get_admin_user
from typing import List
from pydantic import BaseModel

router = APIRouter(prefix="/admin", tags=["Admin"])

class UserStats(BaseModel):
    total_users: int
    total_profiles: int
    recent_analyses: int

@router.get("/stats", response_model=UserStats)
def get_stats(
    current_user: User = Depends(get_admin_user),  # Admin only
    db: Session = Depends(get_db)
):
    # Log admin action
    log = AdminLog(admin_id=current_user.id, action="Viewed stats")
    db.add(log)
    db.commit()
    
    total_users = db.query(User).count()
    total_profiles = db.query(Profile).count()
    recent_profiles = db.query(Profile).limit(10).count()
    
    return {
        "total_users": total_users,
        "total_profiles": total_profiles,
        "recent_analyses": recent_profiles
    }

@router.get("/users")
def get_all_users(
    current_user: User = Depends(get_admin_user),  # Admin only
    db: Session = Depends(get_db)
):
    log = AdminLog(admin_id=current_user.id, action="Viewed all users")
    db.add(log)
    db.commit()
    
    users = db.query(User).all()
    return [{
        "id": u.id, 
        "name": u.name, 
        "email": u.email, 
        "role": u.role,
        "created_at": u.created_at
    } for u in users]

@router.get("/profiles")
def get_all_profiles(
    current_user: User = Depends(get_admin_user),  # Admin only
    db: Session = Depends(get_db)
):
    log = AdminLog(admin_id=current_user.id, action="Viewed all profiles")
    db.add(log)
    db.commit()
    
    profiles = db.query(Profile).order_by(Profile.created_at.desc()).limit(50).all()
    return profiles

@router.get("/logs")
def get_admin_logs(
    current_user: User = Depends(get_admin_user),  # Admin only
    db: Session = Depends(get_db)
):
    logs = db.query(AdminLog).order_by(AdminLog.timestamp.desc()).limit(100).all()
    return logs
