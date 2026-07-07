"""
Database initialization script
Creates all tables and optionally seeds sample data
"""

from backend.database import engine, Base
from backend.models.user import User
from backend.models.profile import Profile
from backend.models.admin_log import AdminLog
from backend.auth.security import get_password_hash
from sqlalchemy.orm import Session

def init_db():
    """Initialize database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")

def seed_sample_data():
    """Seed database with sample data (optional)"""
    from backend.database import SessionLocal
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_user = db.query(User).first()
        if existing_user:
            print("Database already contains data. Skipping seed.")
            return
        
        print("Seeding sample data...")
        
        # Create sample user
        sample_user = User(
            name="Demo User",
            email="demo@example.com",
            password=get_password_hash("demo123")
        )
        db.add(sample_user)
        db.commit()
        db.refresh(sample_user)
        
        # Create sample profile
        sample_profile = Profile(
            user_id=sample_user.id,
            text_content="This is a sample text for demonstration purposes.",
            personality_scores={
                "Openness": 0.65,
                "Conscientiousness": 0.72,
                "Extraversion": 0.58,
                "Agreeableness": 0.68,
                "Neuroticism": 0.35
            },
            emotions={
                "label": "neutral",
                "confidence": 0.6
            },
            sentiment="Neutral",
            stress_level=0.3,
            behavior_metrics={}
        )
        db.add(sample_profile)
        db.commit()
        
        print("✓ Sample data seeded successfully!")
        print(f"  Demo User: demo@example.com / demo123")
        
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 50)
    print("Database Initialization")
    print("=" * 50)
    
    init_db()
    
    # Uncomment to seed sample data
    # seed_sample_data()
    
    print("\nDatabase initialization complete!")
    print("You can now start the application.")
