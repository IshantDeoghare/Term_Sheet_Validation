from datetime import datetime
from pydantic import BaseModel

class DocumentUploadRequest(BaseModel):
    description: str | None

class DocumentMetadata(BaseModel):
    id: int
    file_name: str
    file_type: str
    status: str
    uploaded_at: datetime | None = None

    class Config:
        orm_mode = True
