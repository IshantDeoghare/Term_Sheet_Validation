from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_session
from app.schemas.process import DocumentProcessResponse
from app.services.document_service import DocumentService

router = APIRouter()
service = DocumentService()

@router.post('/upload', response_model=DocumentProcessResponse, summary='Upload a term sheet document')
async def upload_document(file: UploadFile = File(...), session: AsyncSession = Depends(get_session)):
    supported_content_types = [
        'application/pdf',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'image/png',
        'image/jpeg',
        'image/tiff',
    ]
    if file.content_type not in supported_content_types:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Unsupported document format')

    result = await service.process_upload(file, session)
    return result
