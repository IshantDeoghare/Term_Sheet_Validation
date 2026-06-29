from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.auth import Token
from app.services.auth_service import AuthService

router = APIRouter()
service = AuthService()

@router.post('/login', response_model=Token, summary='Authenticate a user')
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    token = await service.authenticate_user(form_data.username, form_data.password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')
    return token
