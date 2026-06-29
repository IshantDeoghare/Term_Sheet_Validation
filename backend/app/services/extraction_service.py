from pathlib import Path
from tempfile import TemporaryDirectory
import fitz

from app.extractors.docx_extractor import DocxExtractor
from app.extractors.pdf_extractor import PdfExtractor
from app.ocr.ocr_service import OcrServiceFactory
from app.utils.file_utils import detect_document_type
from app.core.config import settings

class DocumentExtractionService:
    def __init__(self) -> None:
        self.pdf_extractor = PdfExtractor()
        self.docx_extractor = DocxExtractor()
        self._ocr_service = None

    @property
    def ocr_service(self):
        if self._ocr_service is None:
            self._ocr_service = OcrServiceFactory.create()
        return self._ocr_service

    def extract_text(self, path: Path) -> str:
        document_type = detect_document_type(path)
        if document_type == 'docx':
            return self.docx_extractor.extract_text(path)

        if document_type == 'pdf':
            raw_text = self.pdf_extractor.extract_text(path)
            if raw_text and len(raw_text.strip()) >= 80:
                return raw_text
            return self._ocr_pdf(path)

        if document_type == 'image':
            return self.ocr_service.recognize_text(path)

        raise ValueError(f'Unsupported document type: {document_type}')

    def _ocr_pdf(self, path: Path) -> str:
        extracted_text = []
        document = fitz.open(path)

        with TemporaryDirectory(prefix='pdf_ocr_') as tmpdir:
            for page in document:
                pix = page.get_pixmap(dpi=200)
                image_path = Path(tmpdir) / f'page_{page.number + 1}.png'
                pix.save(str(image_path))
                extracted_text.append(self.ocr_service.recognize_text(image_path))

        return '\n'.join(filter(None, extracted_text))
