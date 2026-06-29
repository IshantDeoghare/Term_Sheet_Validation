from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, Text, Boolean, Float, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(256), unique=True, nullable=False, index=True)
    hashed_password = Column(String(512), nullable=False)
    full_name = Column(String(256), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class DocumentRecord(Base):
    __tablename__ = 'documents'

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String(512), nullable=False)
    file_type = Column(String(128), nullable=False)
    uploaded_by = Column(Integer, nullable=False)
    status = Column(String(64), nullable=False, default='pending')
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

class ValidationRecord(Base):
    __tablename__ = 'validations'

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, nullable=False, index=True)
    trade_id = Column(String(128), nullable=True)
    status = Column(String(64), nullable=False, default='pending')
    summary = Column(Text, nullable=True)
    confidence_score = Column(Float, nullable=True)
    validation_payload = Column(JSON, nullable=True)
    fields = Column(JSON, nullable=True)
    processed_at = Column(DateTime, default=datetime.utcnow)
