from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import config
import os

# Database setup (lazy initialization)
engine = None
SessionLocal = None
Base = declarative_base()

def get_engine():
    global engine
    if engine is None:
        print(f"🔍 Creating database engine: {config.DATABASE_URL}")
        engine = create_engine(config.DATABASE_URL)
        print(f"✅ Database engine created successfully")
    return engine

def get_session_local():
    global SessionLocal
    if SessionLocal is None:
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=get_engine())
    return SessionLocal

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    original_text = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    title = Column(String(500))
    topics = Column(JSON)  # List of topics
    sentiment = Column(String(20))
    keywords = Column(JSON)  # List of keywords
    created_at = Column(DateTime, default=datetime.utcnow)

def get_db():
    """Dependency to get database session"""
    session_local = get_session_local()
    db = session_local()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database tables"""
    try:
        # Get the engine (this will create the directory if needed)
        db_engine = get_engine()
        Base.metadata.create_all(bind=db_engine)
        print("✅ Database initialized successfully")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        raise