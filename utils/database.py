from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class UserProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    input_type = db.Column(db.String(50), nullable=False) # text, voice, image, behaviour, questionnaire
    input_data = db.Column(db.Text, nullable=True) # text content or filename
    prediction_results = db.Column(db.Text, nullable=False) # JSON string of results
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<UserProfile {self.id} - {self.input_type}>"
