from fastapi import Depends, HTTPException, status
from .deps import get_current_user
from ..models.user import User

def get_admin_user(current_user: User = Depends(get_current_user)):
    """
    Dependency to ensure the current user is an admin
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized. Admin access required."
        )
    return current_user
