from pathlib import Path
import fitz
import pdfplumber

class PdfExtractor:
    @staticmethod
    def extract_text(path: Path) -> str:
        text = ''
        with fitz.open(path) as document:
            for page in document:
                text += page.get_text() + '\n'
        if text.strip():
            return text

        with pdfplumber.open(path) as pdf:
            text = '\n'.join(page.extract_text() or '' for page in pdf.pages)
        return text
