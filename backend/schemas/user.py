from pydantic import BaseModel
from typing import Optional

# Setup strings instead of EmailStr to avoid dependency issues on older Python versions
class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    name: str
    password: str
    role: Optional[str] = "user"  # Default to "user", can be "admin"

class UserLogin(BaseModel):
    email: str
    password: str

class UserOut(UserBase):
    id: int
    name: str
    role: str
    
    class Config:
        from_attributes = True
        orm_mode = True  # Keep for backward compatibility if V1 is used

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str  # Include role in token response

class TokenData(BaseModel):
    email: Optional[str] = None
    role: Optional[str] = None
