from pathlib import Path

IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.tiff', '.tif', '.bmp'}
PDF_EXTENSIONS = {'.pdf'}
DOCX_EXTENSIONS = {'.docx'}


def detect_document_type(path: Path) -> str:
    extension = path.suffix.lower()
    if extension in PDF_EXTENSIONS:
        return 'pdf'
    if extension in DOCX_EXTENSIONS:
        return 'docx'
    if extension in IMAGE_EXTENSIONS:
        return 'image'
    return 'unknown'
