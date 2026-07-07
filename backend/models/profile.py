from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, JSON, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Inputs
    text_content = Column(Text, nullable=True)
    audio_path = Column(String(255), nullable=True)
    image_path = Column(String(255), nullable=True)
    
    # Predictions
    personality_scores = Column(JSON) # Big Five
    emotions = Column(JSON) # Emotion distribution
    sentiment = Column(String(50))
    stress_level = Column(Float)
    
    behavior_metrics = Column(JSON) # Typing/Mouse metrics
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="profiles")
