from pathlib import Path
from docx import Document

class DocxExtractor:
    @staticmethod
    def extract_text(path: Path) -> str:
        document = Document(path)
        return '\n'.join(paragraph.text for paragraph in document.paragraphs)
