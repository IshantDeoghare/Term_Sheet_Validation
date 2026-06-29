from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import DocumentRecord

class DocumentRepository:
    async def create(self, session: AsyncSession, file_name: str, file_type: str, status: str) -> DocumentRecord:
        file_type = file_type[:64]
        record = DocumentRecord(
            file_name=file_name,
            file_type=file_type,
            uploaded_by=0,
            status=status,
        )
        session.add(record)
        await session.commit()
        await session.refresh(record)
        return record
