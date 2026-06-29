from datetime import datetime
from pydantic import BaseModel
from typing import Any

class FieldValidation(BaseModel):
    field: str
    expected_value: Any | None
    extracted_value: Any | None
    status: str
    confidence: float

class ValidationHistoryItem(BaseModel):
    document_id: int
    summary: str
    status: str
    confidence_score: float
    processed_at: datetime

    class Config:
        orm_mode = True

class ValidationResult(BaseModel):
    document_id: int
    overall_status: str
    summary: str
    confidence_score: float
    processing_time_seconds: float
    fields: list[FieldValidation]
    created_at: datetime

    class Config:
        orm_mode = True
