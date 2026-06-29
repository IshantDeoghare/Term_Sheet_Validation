from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.validation import ValidationHistoryItem, ValidationResult
from app.repositories.validation_repository import ValidationRepository

class ValidationService:
    def __init__(self) -> None:
        self.repository = ValidationRepository()

    async def get_validation_result(self, document_id: int, session: AsyncSession) -> ValidationResult | None:
        record = await self.repository.get_by_document_id(session, document_id)
        if not record:
            return None

        return ValidationResult(
            document_id=record.document_id,
            overall_status=record.status,
            summary=record.summary or '',
            confidence_score=record.confidence_score or 0.0,
            processing_time_seconds=0.0,
            fields=record.fields or [],
            created_at=record.processed_at,
        )

    async def list_validation_results(self, session: AsyncSession) -> list[ValidationHistoryItem]:
        records = await self.repository.list_all(session)
        return [
            ValidationHistoryItem(
                document_id=record.document_id,
                summary=record.summary or '',
                status=record.status,
                confidence_score=record.confidence_score or 0.0,
                processed_at=record.processed_at,
            )
            for record in records
        ]
