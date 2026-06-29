from pathlib import Path

class PaddleOcrService:
    def __init__(self, use_gpu: bool = False, lang: str = 'en') -> None:
        try:
            from paddleocr import PaddleOCR
        except ImportError as exc:
            raise RuntimeError(
                'PaddleOCR is not installed. Install paddleocr and the correct paddlepaddle wheel, or change OCR_BACKEND.'
            ) from exc

        self.ocr = PaddleOCR(use_angle_cls=True, lang=lang, use_gpu=use_gpu)

    def recognize_text(self, image_path: Path) -> str:
        try:
            results = self.ocr.ocr(str(image_path), cls=True)
        except Exception as exc:
            raise RuntimeError(f'PaddleOCR extraction failed for {image_path}') from exc

        lines: list[str] = []
        for page_result in results or []:
            for line in page_result:
                if len(line) > 1 and line[1]:
                    text_line = str(line[1][0]).strip()
                    if text_line:
                        lines.append(text_line)
        return '\n'.join(lines)
