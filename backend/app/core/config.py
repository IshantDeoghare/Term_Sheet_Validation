import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List

load_dotenv(Path(__file__).resolve().parents[2] / '.env')

class Settings(BaseModel):
    app_name: str = 'AI Term Sheet Validation'
    database_url: str
    jwt_secret_key: str
    jwt_access_token_expire_minutes: int = 60
    gemini_api_key: str
    master_excel_path: str = '/data/master_term_sheet.xlsx'
    paddle_use_gpu: bool = False
    ocr_language: str = 'en'
    ocr_backend: str = 'paddle'
    frontend_origins: List[str] = ['http://localhost:5173']

    class Config:
        case_sensitive = True
        extra = 'forbid'

settings = Settings(
    database_url=os.getenv('DATABASE_URL'),
    jwt_secret_key=os.getenv('JWT_SECRET_KEY'),
    jwt_access_token_expire_minutes=int(os.getenv('JWT_ACCESS_TOKEN_EXPIRE_MINUTES', '60')),
    gemini_api_key=os.getenv('GEMINI_API_KEY'),
    master_excel_path=os.getenv('MASTER_EXCEL_PATH', '/data/master_term_sheet.xlsx'),
    paddle_use_gpu=os.getenv('PADDLE_USE_GPU', 'False').lower() in ('true', '1', 'yes'),
    ocr_language=os.getenv('OCR_LANGUAGE', 'en'),
    ocr_backend=os.getenv('OCR_BACKEND', 'paddle'),
)
