from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import ValidationRecord

class ValidationRepository:
    async def create(
        self,
        session: AsyncSession,
        document_id: int,
        trade_id: str,
        status: str,
        summary: str,
        confidence_score: float,
        validation_payload: dict,
        fields: list[dict],
    ) -> ValidationRecord:
        record = ValidationRecord(
            document_id=document_id,
            trade_id=trade_id,
            status=status,
            summary=summary,
            confidence_score=confidence_score,
            validation_payload=validation_payload,
            fields=fields,
        )
        session.add(record)
        await session.commit()
        await session.refresh(record)
        return record

    async def get_by_document_id(self, session: AsyncSession, document_id: int) -> ValidationRecord | None:
        result = await session.execute(
            select(ValidationRecord).where(ValidationRecord.document_id == document_id)
        )
        return result.scalars().first()

    async def list_all(self, session: AsyncSession) -> list[ValidationRecord]:
        result = await session.execute(
            select(ValidationRecord).order_by(ValidationRecord.processed_at.desc())
        )
        return result.scalars().all()
