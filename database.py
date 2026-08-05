import os
from sqlalchemy import create_engine, Column, String, Text, DateTime, Boolean, Integer, Float, ARRAY, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime, timezone

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(500), nullable=False)
    title_es = Column(String(500))
    slug = Column(String(500), unique=True, nullable=False)
    summary = Column(Text, nullable=False)
    summary_es = Column(Text)
    content = Column(Text)
    content_es = Column(Text)
    source_url = Column(Text, nullable=False)
    source_name = Column(String(100), nullable=False)
    source_favicon = Column(Text)
    image_url = Column(Text)
    published_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=datetime.now(timezone.utc))
    category = Column(String(50))
    tags = Column(ARRAY(String))
    entities = Column(JSON)
    language = Column(String(10), default='en')
    is_featured = Column(Boolean, default=False)
    is_published = Column(Boolean, default=True)
    view_count = Column(Integer, default=0)
    click_count = Column(Integer, default=0)
    affiliate_links = Column(JSON, default=list)
    seo_meta = Column(JSON, default=dict)
    ai_confidence_score = Column(Float)

def get_db_session():
    return SessionLocal()

Base.metadata.create_all(engine)