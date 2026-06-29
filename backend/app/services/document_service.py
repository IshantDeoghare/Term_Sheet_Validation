from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.gemini.gemini_client import GeminiClient
from app.repositories.document_repository import DocumentRepository
from app.schemas.process import DocumentProcessResponse
from app.services.extraction_service import DocumentExtractionService
from app.services.validation_engine import ValidationEngine

class DocumentService:
    def __init__(self) -> None:
        self.extractor = DocumentExtractionService()
        self.gemini_client = GeminiClient()
        self.repository = DocumentRepository()
        self.validation_engine = ValidationEngine()

    async def process_upload(self, file: UploadFile, session: AsyncSession) -> DocumentProcessResponse:
        with TemporaryDirectory(prefix='term_upload_') as work_dir:
            saved_path = await self._save_upload(file, Path(work_dir) / file.filename)
            extracted_text = self.extractor.extract_text(saved_path)
            extracted_json = await self.gemini_client.extract_structured_json(extracted_text)
            record = await self.repository.create(session, file.filename, file.content_type, status='processed')
            validation_result = await self.validation_engine.validate_document(extracted_json, session, record.id)

            return DocumentProcessResponse(
                id=record.id,
                file_name=record.file_name,
                file_type=record.file_type,
                status=record.status,
                extracted_text=extracted_text,
                extracted_json=extracted_json,
                validation_result=validation_result,
                processed_at=datetime.utcnow(),
            )

    async def _save_upload(self, file: UploadFile, destination: Path) -> Path:
        contents = await file.read()
        destination.write_bytes(contents)
        return destination
