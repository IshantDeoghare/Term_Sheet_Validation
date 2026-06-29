from datetime import datetime
from pydantic import BaseModel
from typing import Any
from app.schemas.validation import ValidationResult

class DocumentProcessResponse(BaseModel):
    id: int
    file_name: str
    file_type: str
    status: str
    extracted_text: str
    extracted_json: dict[str, Any]
    validation_result: ValidationResult
    processed_at: datetime

    class Config:
        orm_mode = True
