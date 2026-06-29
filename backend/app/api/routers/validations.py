from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_session
from app.schemas.validation import ValidationHistoryItem, ValidationResult
from app.services.validation_service import ValidationService

router = APIRouter()
service = ValidationService()

@router.get('/history', response_model=list[ValidationHistoryItem], summary='List recent validation results')
async def list_validation_history(session: AsyncSession = Depends(get_session)):
    return await service.list_validation_results(session)

@router.get('/{document_id}', response_model=ValidationResult, summary='Fetch validation result')
async def get_validation(document_id: int, session: AsyncSession = Depends(get_session)):
    result = await service.get_validation_result(document_id, session)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Validation result not found')
    return result
