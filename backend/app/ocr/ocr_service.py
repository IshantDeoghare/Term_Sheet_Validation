from app.core.config import settings
from app.ocr.paddle_ocr import PaddleOcrService

class OcrServiceFactory:
    @staticmethod
    def create() -> PaddleOcrService:
        backend = settings.ocr_backend.lower()
        if backend == 'paddle':
            return PaddleOcrService(use_gpu=settings.paddle_use_gpu, lang=settings.ocr_language)

        raise ValueError(f'Unsupported OCR backend: {settings.ocr_backend}')
