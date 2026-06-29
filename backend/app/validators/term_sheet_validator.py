from rapidfuzz import fuzz
from app.utils.normalization import normalize_currency, normalize_date, normalize_number

class TermSheetValidator:
    def compare_string(self, expected: str | None, actual: str | None) -> dict:
        expected_text = (expected or '').strip()
        actual_text = (actual or '').strip()
        if expected_text.lower() == actual_text.lower():
            return {'expected_value': expected_text, 'extracted_value': actual_text, 'status': 'pass', 'confidence': 1.0}

        score = fuzz.token_sort_ratio(expected_text, actual_text) / 100.0
        status = 'pass' if score >= 0.9 else 'fail'
        return {
            'expected_value': expected_text,
            'extracted_value': actual_text,
            'status': status,
            'confidence': round(score, 2),
        }

    def compare_currency(self, expected: str | None, actual: str | None) -> dict:
        expected_text = normalize_currency(expected)
        actual_text = normalize_currency(actual)
        status = 'pass' if expected_text == actual_text else 'fail'
        confidence = 1.0 if status == 'pass' else 0.6
        return {
            'expected_value': expected_text,
            'extracted_value': actual_text,
            'status': status,
            'confidence': confidence,
        }

    def compare_date(self, expected: str | None, actual: str | None) -> dict:
        expected_text = normalize_date(expected)
        actual_text = normalize_date(actual)
        status = 'pass' if expected_text == actual_text else 'fail'
        confidence = 1.0 if status == 'pass' else 0.55
        return {
            'expected_value': expected_text,
            'extracted_value': actual_text,
            'status': status,
            'confidence': confidence,
        }

    def compare_numeric(self, expected: str | None, actual: str | None) -> dict:
        expected_value = normalize_number(expected)
        actual_value = normalize_number(actual)
        status = 'pass' if expected_value == actual_value else 'fail'
        confidence = 1.0 if status == 'pass' else 0.65
        return {
            'expected_value': expected_value,
            'extracted_value': actual_value,
            'status': status,
            'confidence': confidence,
        }
